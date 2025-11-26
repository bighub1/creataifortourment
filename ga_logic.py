# ga_logic.py
import random
from config import POPULATION_SIZE, MAX_GENERATIONS, MUTATION_RATE, TIME_SLOTS
from database import execute_query

# Global Variables
STUDENT_GROUPS = {}
SUBJECT_DATA = {}
CLASSROOM_DATA = {}
JOBS_TO_SCHEDULE = []

def load_ga_data():
    global STUDENT_GROUPS, SUBJECT_DATA, CLASSROOM_DATA, JOBS_TO_SCHEDULE
    STUDENT_GROUPS.clear(); SUBJECT_DATA.clear(); CLASSROOM_DATA.clear(); JOBS_TO_SCHEDULE.clear()
    
    rooms = execute_query("SELECT classroom, classroomseat, classroomType, department FROM classroom")
    for r in rooms: CLASSROOM_DATA[r['classroom']] = (r['classroomseat'], r['classroomType'], r['department'])
    
    groups = execute_query("SELECT department, year, stdgroup, COUNT(std_id) as c FROM student GROUP BY department, year, stdgroup")
    for g in groups: STUDENT_GROUPS[(g['department'], g['year'], g['stdgroup'])] = g['c']
    
    subs = execute_query("SELECT * FROM subject")
    for s in subs:
        ts = [s[f'teacher_{i}'] for i in range(1,6) if s[f'teacher_{i}']]
        SUBJECT_DATA[s['subject_id']] = {'T': s['theory'], 'L': s['lab'], 'Teachers': ts, 'Name': s['subject_name'], 'Type': 'ห้องปฏิบัติการ' if s['lab']>0 else 'ห้องเรียนรวม'}

    regs = execute_query("SELECT department, year, subject_id FROM registered_courses")
    for r in regs:
        sid = r['subject_id']
        if sid in SUBJECT_DATA:
            s = SUBJECT_DATA[sid]
            for gk, _ in STUDENT_GROUPS.items():
                if gk[0] == r['department'] and gk[1] == r['year']:
                    for _ in range(s['T']): JOBS_TO_SCHEDULE.append({'G': gk, 'ID': sid, 'Ty': 'T', 'Tea': s['Teachers'], 'R': 'ห้องเรียนรวม', 'Name': s['Name']})
                    for _ in range(s['L']): JOBS_TO_SCHEDULE.append({'G': gk, 'ID': sid, 'Ty': 'L', 'Tea': s['Teachers'], 'R': s['Type'], 'Name': s['Name']})

def calculate_fitness(chromosome):
    score = 1000
    slot_map = {}
    for gene in chromosome:
        group, sub_id, type_char, teacher, room, slot, sub_name = gene
        grp_id = f"{group[0]}-{group[1]}-{group[2]}"
        
        if slot not in slot_map: slot_map[slot] = []
        
        if any(x[0] == teacher for x in slot_map[slot]): score -= 100 # ครูชน
        if any(x[1] == room for x in slot_map[slot]): score -= 100 # ห้องชน
        if any(x[2] == grp_id for x in slot_map[slot]): score -= 100 # นร.ชน
        
        slot_map[slot].append((teacher, room, grp_id))
    return score

def run_ga_process():
    pop = []
    for _ in range(POPULATION_SIZE): 
        chromo = []
        for job in JOBS_TO_SCHEDULE:
            gene = (job['G'], job['ID'], job['Ty'], 
                    random.choice(job['Tea']), 
                    random.choice(list(CLASSROOM_DATA.keys())), 
                    random.choice(TIME_SLOTS), 
                    job['Name'])
            chromo.append(gene)
        pop.append(chromo)
    
    best_chromo = None
    best_fit = -999999

    for gen in range(50): # Run 50 generations
        fits = [calculate_fitness(c) for c in pop]
        current_best = max(fits)
        if current_best > best_fit:
            best_fit = current_best
            best_chromo = pop[fits.index(current_best)]
        
        if best_fit >= 1000: break 

        new_pop = []
        for _ in range(POPULATION_SIZE):
            parent = random.choice(pop[:20]) 
            if random.random() < MUTATION_RATE:
                child = list(parent)
                idx = random.randint(0, len(child)-1)
                job = JOBS_TO_SCHEDULE[idx]
                child[idx] = (job['G'], job['ID'], job['Ty'], 
                              random.choice(job['Tea']), 
                              random.choice(list(CLASSROOM_DATA.keys())), 
                              random.choice(TIME_SLOTS), 
                              job['Name'])
                new_pop.append(child)
            else:
                new_pop.append(parent)
        pop = new_pop
        
    return best_chromo, best_fit
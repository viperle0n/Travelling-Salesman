import numpy as np
import random
import pandas as pd

# ΕΙΣΑΓΩΓΗ ΑΠΟΣΤΑΣΕΩΝ ΜΕΤΑΞΥ ΠΟΛΕΩΝ 
distance_matrix = np.array([
    [0, 10, 20, 5, 10],
    [10, 0, 2, 10, 6],
    [20, 2, 0, 7, 1],
    [5, 10, 7, 0, 20],
    [10, 6, 1, 20, 0]
])

# ΑΡΧΙΚΕΣ ΠΑΡΑΜΕΤΡΟΙ
population_size = 1000
generations = 100
mutation_rate = 0.1
replacement_rate = 0.3

print ("ΠΑΡΑΜΕΤΡΟΙ:")
print ("Αρχικός Πληθυσμός :", population_size)
print ("Αναπαραγωγές :", generations)
print ("Μετάλλαξη :", mutation_rate)
print ("Ανανέωση Πληθυσμού :", replacement_rate ,"\n")


# ΠΑΡΑΓΩΓΗ ΤΥΧΑΙΑΣ ΔΙΑΔΡΟΜΗΣ
def generate_tour(n):
    tour = list(range(n))
    random.shuffle(tour)
    return tour


# ΥΠΟΛΟΓΙΣΜΟΣ ΑΠΟΣΤΑΣΗΣ ΔΙΑΔΡΟΜΗΣ
def calculate_distance(tour, distance_matrix):
    distance = 0
    for i in range(len(tour)):
        distance += distance_matrix[tour[i]][tour[(i+1) % len(tour)]]
    return distance


# ΠΑΡΑΓΩΓΗ ΠΛΗΘΥΣΜΟΥ
def generate_population(population_size, n):
    return [generate_tour(n) for _ in range(population_size)]


# ΕΠΙΛΟΓΗ ΓΟΝΕΩΝ
def select_parents(population, fitness, k=3):
    selected = random.sample(list(zip(population, fitness)), k)
    selected.sort(key=lambda x: x[1])
    return selected[0][0], selected[1][0]


# CROSSOVER
def crossover(parent1, parent2):
    n = len(parent1)
    if n < 2:
        return parent1[:], parent2[:]
    point = random.randint(1, n-1)
    child1 = parent1[:point] + [city for city in parent2 if city not in parent1[:point]]
    child2 = parent2[:point] + [city for city in parent1 if city not in parent2[:point]]
    return child1, child2


# ΜΕΤΑΛΛΑΞΗ
def mutate(tour):
    n = len(tour)
    if n < 2:
        return
    if random.random() < mutation_rate:
        i, j = random.sample(range(n), 2)
        tour[i], tour[j] = tour[j], tour[i]


# ΓΕΝΕΤΙΚΟΣ ΑΛΓΟΡΙΘΜΟΣ
def genetic_algorithm(distance_matrix, population_size, generations, mutation_rate, replacement_rate):
    n = len(distance_matrix)
    if n < 2:
        print("Πρέπει να υπάρχουν τουλάχιστον 2 πόελεις.")
        return []

    population = generate_population(population_size, n)
    best_tour = min(population, key=lambda tour: calculate_distance(tour, distance_matrix))
    best_distance = calculate_distance(best_tour, distance_matrix)

    for generation in range(generations):
        fitness = [calculate_distance(tour, distance_matrix) for tour in population]
        new_population = []

        # ΕΠΙΛΟΓΗ
        for _ in range(population_size // 2):
            parent1, parent2 = select_parents(population, fitness)
            child1, child2 = crossover(parent1, parent2)
            new_population.extend([child1, child2])

        # ΜΕΤΑΛΛΑΞΗ
        for tour in new_population:
            mutate(tour)

        # ΑΝΤΙΚΑΤΑΣΤΑΣΗ ΠΛΗΘΥΣΜΟΥ
        population = sorted(population + new_population, key=lambda tour: calculate_distance(tour, distance_matrix))[:population_size]

        # ΕΠΙΛΟΓΗ ΚΑΛΥΤΕΡΗΣ ΛΥΣΗΣ
        current_best_tour = min(population, key=lambda tour: calculate_distance(tour, distance_matrix))
        current_best_distance = calculate_distance(current_best_tour, distance_matrix)

        if current_best_distance < best_distance:
            best_tour, best_distance = current_best_tour, current_best_distance

        #print(f'Αναπαραγωγή {generation + 1}: Καλύτερη Απόσταση = {best_distance}')

    return best_tour, best_distance



best_tour, best_distance = genetic_algorithm(distance_matrix, population_size, generations, mutation_rate, replacement_rate)
print(f'Καλύτερη διαδρομή: {best_tour}')
print(f'Απόσταση: {best_distance}')


import random
import numpy as np
import string

targetString = "Hello"
populationSize = 20 #adjustable
mutationRate = 0.1 #adjustable
genes = string.ascii_letters + string.punctuation + " "

def generateRandomString(length):
    return "".join(random.choice(genes) for _ in range(length))

def calculateFitness(indiv):
    fitness = 0
    for correct, actual in zip(targetString, indiv):
        if correct == actual:
            fitness += 1
    return fitness

def breed(parent1, parent2):
    splitPoint = random.randint(0, len(targetString) - 1)
    child = parent1[:splitPoint] + parent2[splitPoint:]
    return child

def mutate(child):
    childList = list(child)
    for i in range(len(childList)):
        if random.random() < mutationRate:
            childList[i] = random.choice(genes)
    return "".join(childList)

def main():
    targetLength = len(targetString)
    population = [generateRandomString(targetLength) for _ in range(populationSize)]

    generation = 1

    while True:
        fitnessScore = np.array([calculateFitness(ind) for ind in population])
        bestFitness = np.max(fitnessScore)
        bestIndex = np.argmax(fitnessScore)
        bestIndiv = population[bestIndex]

        print(f"Generation {generation:4} | Best string: '{bestIndiv}' | Fitness: {bestFitness}/{targetLength}")

        if bestIndiv == targetString:
            print(f"\nSuccess! Target reached in {generation} generations.")
            break

        newPopulation = []
        newPopulation.append(bestIndiv)

        #Calculate selection probabilities
        if np.sum(fitnessScore) == 0:
            probabilities = None
        else:
            probabilities = fitnessScore / np.sum(fitnessScore)

        while len(newPopulation) < populationSize:
            parents = np.random.choice(population, size=2, p=probabilities, replace=False)
            parent1, parent2 = parents[0], parents[1]

            child = breed(parent1, parent2)
            child = mutate(child)
            newPopulation.append(child)
        
        population = newPopulation
        generation += 1

if __name__ == "__main__":
    main()
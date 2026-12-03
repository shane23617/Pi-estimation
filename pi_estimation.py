import random as rnd
import statistics as st
"""
Goal: pi = 3.14159
"""
class PiEstimator:

    def  estimate_pi(self,radius,total_points):
        inside_circle = 0
        points_square = 0
        x , y = 0, 0
        for _ in range(total_points):
            x , y = rnd.uniform(-radius, radius), rnd.uniform(-radius,radius)
            if x ** 2 + y ** 2 <= radius ** 2:
                inside_circle += 1

        return (inside_circle / total_points) * 4

if __name__ == "__main__":
    radius = float(input("Enter radius: "))
    total_points = int(input("Enter total points: "))
    num_iterations = int(input("Enter number of iterations: "))
    start = PiEstimator()
    pi_estimates = []
    for i in range(num_iterations):
        pi = round(start.estimate_pi(radius, total_points),5)
        pi_estimates.append(pi)

    print("pi estimates: ", pi_estimates)
    print("Estimated pi: ", st.mean(pi_estimates))
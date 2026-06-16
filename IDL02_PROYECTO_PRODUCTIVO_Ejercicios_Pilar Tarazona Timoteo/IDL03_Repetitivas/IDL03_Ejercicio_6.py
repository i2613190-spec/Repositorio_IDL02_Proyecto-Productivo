import time

for horas in range(24):
    for minutos in range(60):
        for segundos in range(60):

            print(f"\r{horas:02}:{minutos:02}:{segundos:02}", end="")
            time.sleep(1)
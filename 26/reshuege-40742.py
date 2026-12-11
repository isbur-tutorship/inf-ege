# reshuege-40742
start_time = 1633305600
week = 7 * 24 * 60 * 60
end_time = start_time + week
Timeline = []
for i in range(week):
    Timeline.append(0)

f = open("26_40742.txt")
N = f.readline()
A = f.readlines() 
for i in range(len(A)):
    A[i] = [int(x) for x in A[i].split()]
f.close()

count = 0
for proc in A:
    if (proc[0] < start_time) and (proc[1] > start_time or proc[1] == 0):
        count += 1
    if start_time <= proc[0] <= end_time:
        Timeline[proc[0] - start_time] += 1
    if start_time <= proc[1] <= end_time:
        Timeline[proc[1] - start_time] -= 1

max_process = 0
s = 0
for t in Timeline:
    count += t
    if count > max_process:
        max_process = count
        s = 0
    if count == max_process:
        s += 1

print(max_process, s)
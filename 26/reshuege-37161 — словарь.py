# reshuege-37161 — словарь
def check_seat_pattern(first_seat, row):
    return (first_seat in row) \
    and ((first_seat + 1) not in row) \
    and ((first_seat + 2) not in row) \
    and ((first_seat + 3) in row)


f = open("26_37161.txt")
N = int(f.readline())
A = {}
for i in range(N):
    s = f.readline()
    s = s.split()
    s = [int(x) for x in s]
    if s[0] in A:
        A[s[0]][s[1]] = 1
    else:
        A[s[0]] = {}
        A[s[0]][s[1]] = 1
f.close()

min_seats = {}
row_number_max = -1
for row_number in A:
    min_seats[row_number] = 100001
    row = A[row_number]
    for seat_number in row:
        flag = False
        if check_seat_pattern(seat_number - 3, row):
            s = seat_number - 2
            flag = True
        elif check_seat_pattern(seat_number, row):
            s = seat_number + 1
            flag = True

        if flag == True:
            if row_number > row_number_max:
                row_number_max = row_number
            if s < min_seats[row_number]:
                min_seats[row_number] = s

print(row_number_max, min_seats[row_number_max])
        
            
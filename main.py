import time
from copy import deepcopy

ROD_AMOUNT = 3
disk_amount = 5


def move(from_rod, to_rod, record=True):
    global moves, visualize
    if record:
        disk = rods[from_rod - 1][len(rods[from_rod - 1]) - 1]
        rods[from_rod - 1].pop()
        rods[to_rod - 1].append(disk)
        moves += 1
        print(f"Шаг {moves}:\nПереместить диск со стержня {from_rod} на стержень {to_rod}")
        if visualize == "Y":
            for i in range(disk_amount - 1, -1, -1):
                for j in range(ROD_AMOUNT):
                    try:
                        print(rods[j][i], end='\t')
                    except IndexError:
                        print('-', end='\t')
                print()
        print()
    else:
        new_rods = deepcopy(rods)
        disk = new_rods[from_rod - 1][len(new_rods[from_rod - 1]) - 1]
        new_rods[from_rod - 1].pop()
        new_rods[to_rod - 1].append(disk)
        return new_rods


def result():
    global moves, rods
    print("-" * 30, f"\nРезультат: {moves} шагов затрачено на сборку\nДиски собраны на башне {rods.index(max(rods, key=lambda x: len(x))) + 1}")


def tower_of_hanoi(start, end, aux, q=disk_amount):
    if q == 0:
        return
    tower_of_hanoi(start, aux, end, q - 1)
    move(start, end)
    tower_of_hanoi(aux, end, start, q - 1)


while True:
    try:
        mode = int(input("Введите 1 для классического режима, 2 для режима с разбросанными дисками (3 диска, поддерживает цвета вместо чисел), 3 для режима с разбросанными дисками (любое количество дисков): "))
        if mode == 1:
            start_rod = int(input("Введите номер штыря с дисками: "))
            end_rod = int(input("Введите номер штыря, на который нужно переместить диски: "))
            if start_rod not in [1, 2, 3] or end_rod not in [1, 2, 3]:
                print("Неверный формат ввода")
                continue
            if start_rod == end_rod:
                print("Башня уже на нужном штыре. Выполнено за 0 шагов.")
                continue
            disk_amount = int(input("Введите количество дисков: "))
            rods = [[], [], []]
            for i in range(disk_amount, 0, -1):
                rods[start_rod - 1].append(i)
            moves = 0
            visualize = input("Визуализировать вывод? (Y/N): ")
            print("Расположение дисков в начале:")
            if visualize == "Y":
                for i in range(disk_amount - 1, -1, -1):
                    for j in range(ROD_AMOUNT):
                        try:
                            print(rods[j][i], end='\t')
                        except IndexError:
                            print('-', end='\t')
                    print()
            print()
            aux_rod = [1, 2, 3]
            aux_rod.remove(start_rod)
            aux_rod.remove(end_rod)
            aux_rod = aux_rod[0]
            ticns = time.perf_counter_ns()
            tics = time.perf_counter()
            tower_of_hanoi(start_rod, end_rod, aux_rod, disk_amount)
            tocns = time.perf_counter_ns()
            tocs = time.perf_counter()
            print(f"Работа выполнена за {tocns - ticns:0.4f} наносекунд ({tocs - tics:0.4f} секунд)")
        elif mode == 2:
            disk_amount = 3
            rods = [[], [], []]
            indexes = []
            fail = False
            for i in range(disk_amount, 0, -1):
                index = int(input(f"Введите номер штыря для диска с диаметром {i} см: "))
                if index not in [1, 2, 3]:
                    print("Неверный формат ввода")
                    fail = True
                    break
                rods[index - 1].append(i)
                indexes.append(index)
            if fail:
                continue
            end_rod = int(input("Введите номер штыря, на который нужно переместить диски: "))
            if end_rod not in [1, 2, 3]:
                print("Неверный формат ввода")
                continue
            if len(rods[end_rod - 1]) == disk_amount:
                print("Башня уже на нужном штыре. Выполнено за 0 шагов.")
                continue
            moves = 0
            visualize = input("Визуализировать вывод? (Y/N): ")
            colors = input("Использовать цвета? (Y/N): ")
            if colors == "Y":
                rods[indexes[0] - 1][0] = "🟩"
                if len(rods[indexes[1] - 1]) == 1:
                    rods[indexes[1] - 1][0] = "🟥"
                else:
                    rods[indexes[1] - 1][1] = "🟥"
                if len(rods[indexes[2] - 1]) == 1:
                    rods[indexes[2] - 1][0] = "🟧"
                elif len(rods[indexes[2] - 1]) == 2:
                    rods[indexes[2] - 1][1] = "🟧"
                else:
                    rods[indexes[2] - 1][2] = "🟧"
            print("Расположение дисков в начале:")
            if visualize == "Y":
                for i in range(disk_amount - 1, -1, -1):
                    for j in range(ROD_AMOUNT):
                        try:
                            print(rods[j][i], end='\t')
                        except IndexError:
                            print('-', end='\t')
                    print()
            print()
            if len(rods[indexes[0] - 1]) == 1:
                move(indexes[1], indexes[0])
                move(indexes[2], indexes[0])
            elif len(rods[indexes[0] - 1]) == 2:
                if rods[indexes[0] - 1][1] == 2:
                    move(indexes[2], indexes[0])
            else:
                empty = [1, 2, 3]
                for i in indexes:
                    if i in empty:
                        empty.remove(i)
                empty = empty[0]
                move(indexes[0], empty)
                move(indexes[1], indexes[0])
                move(empty, indexes[0])
            aux_rod = [1, 2, 3]
            aux_rod.remove(indexes[0])
            aux_rod.remove(end_rod)
            aux_rod = aux_rod[0]
            ticns = time.perf_counter_ns()
            tics = time.perf_counter()
            tower_of_hanoi(indexes[0], end_rod, aux_rod, disk_amount)
            tocns = time.perf_counter_ns()
            tocs = time.perf_counter()
            print(f"Работа выполнена за {tocns - ticns:0.4f} наносекунд ({tocs - tics:0.4f} секунд)")
        elif mode == 3:
            disk_amount = int(input("Количество дисков: "))
            rods = [[], [], []]
            indexes = []
            fail = False
            for i in range(disk_amount, 0, -1):
                index = int(input(f"Введите номер штыря для диска с диаметром {i} см: "))
                if index not in [1, 2, 3]:
                    print("Неверный формат ввода")
                    fail = True
                    break
                rods[index - 1].append(i)
                indexes.append(index)
            if fail:
                continue
            end_rod = int(input("Введите номер штыря, на который нужно переместить диски: "))
            if end_rod not in [1, 2, 3]:
                print("Неверный формат ввода")
                continue
            if len(rods[end_rod - 1]) == disk_amount:
                print("Башня уже на нужном штыре. Выполнено за 0 шагов.")
                continue
            moves = 0
            visualize = input("Визуализировать вывод? (Y/N): ")
            # colors = 'n'
            # if colors == "Y":
            #     rods[indexes[0] - 1][0] = "🟩"
            #     if len(rods[indexes[1] - 1]) == 1:
            #         rods[indexes[1] - 1][0] = "🟥"
            #     else:
            #         rods[indexes[1] - 1][1] = "🟥"
            #     if len(rods[indexes[2] - 1]) == 1:
            #         rods[indexes[2] - 1][0] = "🟧"
            #     elif len(rods[indexes[2] - 1]) == 2:
            #         rods[indexes[2] - 1][1] = "🟧"
            #     else:
            #         rods[indexes[2] - 1][2] = "🟧"
            print("Расположение дисков в начале:")
            if visualize == "Y":
                for i in range(disk_amount - 1, -1, -1):
                    for j in range(ROD_AMOUNT):
                        try:
                            print(rods[j][i], end='\t')
                        except IndexError:
                            print('-', end='\t')
                    print()
            if len(rods[indexes[0] - 1]) == disk_amount:
                pass

            ticns = time.perf_counter_ns()
            tics = time.perf_counter()

            previous_positions = []
            stop = False
            while len(rods[0]) != disk_amount and len(rods[1]) != disk_amount and len(rods[2]) != disk_amount:
                variants = []
                for n in range(ROD_AMOUNT):
                    for m in range(ROD_AMOUNT):
                        if n == m or len(rods[m]) == 0:
                            continue
                        if len(rods[n]) == 0:
                            variants.append([n + 1, m + 1, disk_amount])
                        elif rods[n][-1] > rods[m][-1]:
                            variants.append([n + 1, m + 1, rods[m][-1]])
                variants.sort(key=lambda x: x[2])
                moved = False
                for v in variants:
                    outcome = move(v[1], v[0], False)
                    if not (outcome in previous_positions):
                        moved = True
                        move(v[1], v[0])
                        previous_positions.append(outcome)
                        break
                if not moved:
                    print("Алгоритм застрял, ещё не придумал как это исправить")
                    stop = True
                    break
            if stop:
                continue
            start_rod = rods.index(max(rods, key=lambda x: len(x))) + 1
            if start_rod != end_rod:
                aux_rod = [1, 2, 3]
                aux_rod.remove(start_rod)
                aux_rod.remove(end_rod)
                aux_rod = aux_rod[0]
                tower_of_hanoi(rods.index(max(rods, key=lambda x: len(x))) + 1, end_rod, aux_rod, disk_amount)
            tocns = time.perf_counter_ns()
            tocs = time.perf_counter()
            print(f"Работа выполнена за {tocns - ticns:0.4f} наносекунд ({tocs - tics:0.4f} секунд)")
    except:
        print("НеверныЙ формат ввода")

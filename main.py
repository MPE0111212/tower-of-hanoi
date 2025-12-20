import time

ROD_AMOUNT = 3
disk_amount = 5


def move(from_rod, to_rod, record=True):
    global moves, visualize
    disk = rods[from_rod - 1][len(rods[from_rod - 1]) - 1]
    rods[from_rod - 1].pop()
    rods[to_rod - 1].append(disk)
    if record:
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
    except Exception as e:
        print("Неверный формат ввода")

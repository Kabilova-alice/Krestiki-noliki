import sys
import pygame

pygame.init()

len_out = 500
len_in = 400
len_indent = (len_out - len_in) // 2
black = (0, 0, 0)
white = (255, 255, 255)
# screen = pygame.display.set_mode((len_out, len_out))
# pygame.display.set_caption("Меню иргы")
# screen.fill(white)
screen = pygame.display.set_mode((len_out, len_out))
pygame.display.set_caption("Крестики нолики")
screen.fill(white)


# находжение координат для рисования поля
def fct_nol(one, two):
    x0 = len_indent + len_in // 3 * one
    y0 = len_indent + len_in // 3 * two
    ind0 = x0, y0
    ind1 = x0 + len_in // 3, y0
    ind2 = x0, y0 + len_in // 3
    ind3 = x0 + len_in // 3, y0 + len_in // 3
    return ind0, ind1, ind2, ind3


# рисование крестиков
def fct_kres(one, two):
    x0 = len_indent + len_in // 3 * one
    y0 = len_indent + len_in // 3 * two
    l_10 = len_in // 10
    l_3 = len_in // 3
    ind0 = x0 + l_10, y0 + l_10
    ind1 = x0 + l_3 - l_10, y0 + l_10
    ind2 = x0 + l_10, y0 + l_3 - l_10
    ind3 = x0 + l_3 - l_10, y0 + l_3 - l_10

    return ind0, ind1, ind2, ind3


# индекс нажатого поля
def region(e):
    for i in range(2):
        if len_in // 3 + len_indent > e[0]:
            one = 0
        elif len_in // 3 * 2 + len_indent > e[0] and len_in // 3:
            one = 1
        else:
            one = 2
        if len_in // 3 + len_indent > e[1]:
            two = 0
        elif len_in // 3 * 2 + len_indent > e[1] and len_in // 3:
            two = 1
        else:
            two = 2

    return one, two


# нахождение индексов двух квадратов ряда победитиля
def win(mas):
    step = 0
    for i in mas:
        for j in i:
            if j != 0:
                if j != 0:
                    step += 1
    if step > 5:
        n_or_win = "win"
        en = 1
        while en == 1:
            pole1 = [0, 0]
            pole2 = [0, 0]

            # цикл проверяющий 3 варианта по вертикали
            k = -1  # индекс по оси x в цикле по вертикале
            for i in mas:
                k += 1
                summ = abs(sum(i))
                if summ == 3:
                    pole1 = [k, 0]
                    pole2 = [k, 2]
                    return pole1, pole2, n_or_win

                # цикл проверяющий 3 варианта по горизонтали
            for i in range(3):
                summ = 0
                for j in range(3):
                    summ = summ + mas[j][i]
                summ = abs(summ)
                if summ == -3 or summ == 3:
                    pole1 = [0, i]
                    pole2 = [2, i]
                    return pole1, pole2, n_or_win

                # цикл проверяющий вариант с верхнего левого угла до нижнего правого
            summ = 0
            for i in range(3):
                summ = summ + mas[i][i]
                summ = abs(summ)
                if summ == 3:
                    pole1 = [0, 0]
                    pole2 = [2, 2]
                    return pole1, pole2, n_or_win

            # цикл проверяющий вариант с верхнего правого угла до нижнего левого
            summ = 0
            for i in range(3):
                summ += mas[i][2 - i]
                summ = abs(summ)
                if summ == 3:
                    pole1 = [2, 0]
                    pole2 = [0, 2]
                    return pole1, pole2, n_or_win
                else:
                    n = 0
                    for i in mas:
                        for j in i:
                            if j == 0:
                                n += 1
                    if n == 0:
                        n_or_win = "n"
                return pole1, pole2, n_or_win


# рисуем линию в победившем ряду
def row(pole1, pole2):
    if pole1[1] == pole2[1]:
        pole1 = (len_indent, len_indent + len_in // 3 // 2 + len_in // 3 * pole1[1])
        pole2 = (len_indent + len_in, len_indent + len_in // 3 // 2 + len_in // 3 * pole2[1])
        pygame.draw.line(screen, black, pole1, pole2, 3)
        pygame.display.update()
    if pole1 == [0, 0] and pole2 == [2, 2]:
        pole1 = (len_indent, len_indent)
        pole2 = (len_indent + len_in, len_indent + len_in)
        pygame.draw.line(screen, black, pole1, pole2, 3)
        pygame.display.update()
    if pole1 == [2, 0] and pole2 == [0, 2]:
        pole1 = (len_indent + len_in, len_indent)
        pole2 = (len_indent, len_indent + len_in)
        pygame.draw.line(screen, black, pole1, pole2, 3)
        pygame.display.update()
    if pole1[0] == pole2[0]:
        pole1 = (len_indent + len_in // 3 // 2 + len_in // 3 * pole1[0], len_indent)
        pole2 = (len_indent + len_in // 3 // 2 + len_in // 3 * pole2[0], len_indent + len_in)
        pygame.draw.line(screen, black, pole1, pole2, 3)
        pygame.display.update()


# пишем кто победил
def pr_winner(winner):
    font = pygame.font.SysFont('comicsansms', len_indent // 2)
    follow = font.render(winner, 2, black)
    koord1 = len_indent
    koord2 = len_indent + len_in + len_indent // 3
    screen.blit(follow, (koord1, koord2))
    pygame.display.update()


def game():
    screen1 = pygame.display.set_mode((len_out, len_out))
    pygame.display.set_caption("Крестики нолики")
    screen1.fill(white)

    # рисуем прямоугольник
    pygame.draw.rect(screen1, black, (len_indent, len_indent, len_in, len_in), 2)

    # горизонтальные линии
    x0 = (len_out - len_in) // 2
    y1 = len_in // 3 + x0
    x3 = x0 + len_in
    X1 = len_indent + len_in // 3
    Y0 = len_indent
    Y3 = Y0 + len_in
    for i in range(2):
        pygame.draw.line(screen1, black, (x0, y1), (x3, y1), 2)
        pygame.draw.line(screen1, black, (X1, Y0), (X1, Y3), 2)

        X1 += len_in // 3
        Y3 = Y0 + len_in
        y1 += len_in // 3
    pygame.display.update()
    mas = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
    bool_znak = True  # рисует крестик или нолик в зависимости от значения
    bool_game = True  # показывает главный экран или заканчивает игру

    while bool_game:
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                break
            elif event.type == pygame.MOUSEBUTTONDOWN:
                e = event.pos
                # print(e)
                one, two = region(e)
                print(one, two)
                if mas[one][two] == 0:
                    if bool_znak == True:
                        l = len_in // 4
                        ind0, ind1, ind2, ind3 = fct_kres(one, two)
                        pygame.draw.line(screen1, black, ind0, ind3, 3)
                        pygame.draw.line(screen1, black, ind1, ind2, 3)
                        bool_znak = False
                        mas[one][two] = 1
                    else:
                        ind0, ind1, ind2, ind3 = fct_nol(one, two)
                        centr = ind0[0] + (ind1[0] - ind0[0]) // 2, ind0[1] + (ind2[1] - ind0[1]) // 2
                        pygame.draw.circle(screen1, black, centr, len_in // 3 // 2 // 5 * 3, 2)
                        bool_znak = True
                        mas[one][two] = -1

                    pygame.display.update()
                    winner = " "
                    pole1, pole2, n_or_win = win(mas)
                    if n_or_win == "win":
                        if pole1 != [0, 0] or pole2 != [0, 0]:
                            print(pole1, pole2)
                            row(pole1, pole2)

                            if mas[pole1[0]][pole1[1]] == 1:
                                winner = "Победили крестики"
                                # print(mas[pole1[0]][pole1[1]])
                            if mas[pole1[0]][pole1[1]] == -1:
                                winner = "Победили нолики"
                            pr_winner(winner)
                            bool_game = False
                    else:
                        winner = "Ничья"
                        pr_winner(winner)
                        bool_game = False


# рисуем 3 кнопки: играть, создатели, выйти
def menu_but():
    # кнопка "Игра"
    len_but = len_out // 9 * 6
    wid_but = len_out // 9 * 1.5
    pygame.draw.rect(screen, black, (len_out // 9 * 1.5, len_out // 9 * 1.5, len_but, wid_but), 2)
    font = pygame.font.Font(None, len_out // 9)
    text = font.render("Игра", True, black)
    text_rect = text.get_rect(center=(len_out / 2, wid_but * 1.5))
    screen.blit(text, text_rect)
    # кнопка "Создатели"
    pygame.draw.rect(screen, black, (len_out // 9 * 1.5, len_out // 9 * 4, len_but, wid_but), 2)
    font = pygame.font.Font(None, len_out // 9)
    text = font.render("Создатели", True, black)
    text_rect = text.get_rect(center=(len_out / 2, wid_but * 3.20))
    screen.blit(text, text_rect)
    # кнопка "Выход"
    pygame.draw.rect(screen, black, (len_out // 9 * 1.5, len_out // 9 * 6.5, len_but, wid_but), 2)
    font = pygame.font.Font(None, len_out // 9)
    text = font.render("Выход", True, black)
    text_rect = text.get_rect(center=(len_out / 2, wid_but * 4.75))
    screen.blit(text, text_rect)


def klick_menu(e):
    len_but = len_out // 9 * 6
    wid_but = len_out // 9 * 1.5
    if e[0] > wid_but and e[0] < len_but + wid_but:
        if e[1] > wid_but and e[1] < wid_but * 2:
            name = "Игра"
        elif e[1] > wid_but * 2 + len_out // 9 and e[1] < wid_but * 3 + len_out // 9:
            name = "Создатели"
        elif e[1] > wid_but * 3 + len_out // 9 * 2 and e[1] < wid_but * 4 + len_out // 4.5:
            name = "Выход"
        else:
            name = "Пусто"
    else:
        name = "Пусто"
    return name


def creator():
    screen0 = pygame.display.set_mode((len_out, len_out))
    pygame.display.set_caption("Создатели")
    screen0.fill(white)
    font = pygame.font.SysFont('comicsansms', len_indent // 3 * 2)
    follow = font.render("Создатель: Кабилова Алиса ", 2, black)
    koord1 = len_indent
    koord2 = len_indent
    screen.blit(follow, (koord1, koord2))
    font = pygame.font.SysFont('comicsansms', len_indent // 3 * 2)
    follow = font.render("Руководитель: Кабилов Марсель", 2, black)
    koord1 = len_indent
    koord2 = len_indent * 2
    screen.blit(follow, (koord1, koord2))
    pygame.display.update()


def main():
    # screen = pygame.display.set_mode((len_out, len_out))
    # pygame.display.set_caption("Меню иргы")
    # screen.fill(white)
    # menu_but()
    # pygame.display.update()
    main_menu = True
    while main_menu:
        menu_but()
        pygame.display.update()
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                break
            elif event.type == pygame.MOUSEBUTTONDOWN:
                e = event.pos
                # print(e)
                name = klick_menu(e)
                # print(name)
                if name == "Игра":
                    game()
                if name == "Выход":
                    main_menu = False
                if name == "Создатели":
                    creator()


if __name__ == '__main__':
    sys.exit(main())



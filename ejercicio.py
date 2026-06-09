

def imprimir(mat):
    for f in mat:
        print(f)
    print()

def validar(lab, res, f, c):
    if f < 0 or f >= len(lab):
        return False
    if c < 0 or c >= len(lab[0]):
        return False
    if lab[f][c] == 0:
        return False
    if res[f][c] == 1:
        return False
    return True

def laberinto(lab, res, f, c, fila_sal, col_sal):

    if f == fila_sal and c == col_sal:
        if lab[f][c] == 1:
            res[f][c] = 1
            imprimir(res)
            return True
        else:
            return False
    else:
        if validar(lab, res, f, c):
            res[f][c] = 1
            imprimir(res)
            if laberinto(lab, res, f, c+1, fila_sal, col_sal):
                return True
            elif laberinto(lab, res, f+1, c, fila_sal, col_sal):
                return True
            elif laberinto(lab, res, f, c-1, fila_sal, col_sal):
                return True
            elif laberinto(lab, res, f-1, c, fila_sal, col_sal):
                return True
            else:
                res[f][c] = 0
                return False
        else:
            return False

lab = [
    [1,1,1,1,0,1,1,1,1],
    [1,0,0,1,0,1,0,0,0],
    [1,1,0,1,1,1,1,0,1],
    [0,1,0,1,0,0,1,0,1],
    [1,1,1,1,1,1,1,1,1],
    [1,0,1,0,0,0,1,0,1],
    [1,1,1,1,0,1,1,0,1],
    [1,0,0,1,0,1,0,0,1],
    [1,1,1,1,0,1,1,1,1]
]

res = [[0 for _ in range(9)] for _ in range(9)]


fila_sal = 8
col_sal = 8

if laberinto(lab, res, 0, 0, fila_sal, col_sal):
    print("Escapamos")
else:
    print("SIN salida")
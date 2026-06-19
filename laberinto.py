import time


LABERINTO_ORIGINAL = [
    ['F',  1,  1,  1,  0,  1,  1,  1,  1],
    [-2 ,  0,  0, -1,  0,  1,  0,  1,  0],
    [ 1 ,  1,  0,  1,  1,  1,  0,  1,  0],
    [ 0 ,  1,  0, -1,  0,  0,  0, -1,  0],
    [ 1 ,  1,  1,  1,  1,  1,  1,  1,  0],
    [-1 ,  0,  0,  0,  0,  0,  0,  1,  1],
    [ 1 ,  1,  1,  1, -1,  1,  1,  1,  0],
    [ 1 ,  0,  0,  1,  0,  1,  0,  1,  0],
    ['I',  1, -1,  1,  1,  1,  0,  1,  1]
]


FILAS = len(LABERINTO_ORIGINAL)
COLUMNAS = len(LABERINTO_ORIGINAL[0])

MOVIMIENTOS = [
    (1, 0, "Abajo"),
    (0, 1, "Derecha"),
    (-1, 0, "Arriba"),
    (0, -1, "Izquierda")
]

def obtener_valor(celda):
    """Convierte los caracteres especiales 'I' y 'F' a su valor numérico 1."""
    if celda == 'I' or celda == 'F':
        return 1
    return celda

def imprimir_matriz(matriz, camino_actual=None):
    """Muestra de forma bonita la matriz en la consola."""
    for r in range(FILAS):
        fila_str = []
        for c in range(COLUMNAS):
            if camino_actual and (r, c) in camino_actual:
            
                fila_str.append(f"[{matriz[r][c]}]".rjust(6))
            else:
                fila_str.append(str(matriz[r][c]).rjust(6))
        print(" ".join(fila_str))
    print("-" * 60)

def resolver_laberinto():
    
    inicio_x, inicio_y = FILAS - 1, 0
    
    fin_x, fin_y = 0, 0
    

    vidas_iniciales = 3
    

    visitados = set()
    camino_exitoso = []

    print("=== LABERINTO ORIGINAL ===")
    imprimir_matriz(LABERINTO_ORIGINAL)

    def backtrack(x, y, vidas_restantes, paso):
    
        if not (0 <= x < FILAS and 0 <= 0 <= y < COLUMNAS) or obtener_valor(LABERINTO_ORIGINAL[x][y]) == 0:
            return False
        

        if (x, y) in visitados:
            return False
        
    
        valor = obtener_valor(LABERINTO_ORIGINAL[x][y])
        nuevas_vidas = vidas_restantes
        if valor < 0:
            nuevas_vidas += valor 
            
    
        if nuevas_vidas <= 0:
            return False
        
        
        visitados.add((x, y))
        camino_exitoso.append((x, y))
        
    
        print(f"Paso {paso}: Ratón se mueve a ({x}, {y}) | Celda: {LABERINTO_ORIGINAL[x][y]} | Vidas restantes: {nuevas_vidas}")
        imprimir_matriz(LABERINTO_ORIGINAL, camino_exitoso)
        time.sleep(0.1) 

    
        if x == fin_x and y == fin_y:
            return True
        
    
        for dx, dy, direccion in MOVIMIENTOS:
            if backtrack(x + dx, y + dy, nuevas_vidas, paso + 1):
                return True
                
    
        camino_exitoso.pop()
        visitados.remove((x, y))
        return False


    if backtrack(inicio_x, inicio_y, vidas_iniciales, 1):
        print("\n¡ÉXITO! El ratón logró salir del laberinto de forma segura.")
        print("\n=== MATRIZ CON EL CAMINO DE SALIDA ===")
        imprimir_matriz(LABERINTO_ORIGINAL, camino_exitoso)
    else:
        print("\n¡FRACASO! No existe ningún camino viable con vidas suficientes para salir.")

if __name__ == "__main__":
    resolver_laberinto()
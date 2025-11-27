# Calculadora Simple con GUI

Una calculadora simple con interfaz gráfica de usuario construida con Python y Tkinter.

## Características

- Interfaz gráfica moderna y fácil de usar
- Operaciones básicas: suma (+), resta (-), multiplicación (*), división (/)
- Operación de módulo (%)
- Botón de borrado (C) para limpiar todo
- Botón de retroceso (←) para eliminar el último carácter
- Soporte para números decimales
- Manejo de errores (división por cero, etc.)
- Diseño colorido y responsivo

## Requisitos

- Python 3.x
- Tkinter (incluido en la mayoría de las instalaciones de Python)

## Instalación

1. Clona este repositorio o descarga el archivo `calculator.py`

2. Asegúrate de tener Python 3 instalado:
```bash
python3 --version
```

## Uso

Ejecuta la calculadora con el siguiente comando:

```bash
python3 calculator.py
```

O hazlo ejecutable y ejecútalo directamente:

```bash
chmod +x calculator.py
./calculator.py
```

## Cómo usar la calculadora

1. **Números**: Haz clic en los botones numéricos (0-9) para ingresar números
2. **Operaciones**: Haz clic en +, -, *, / o % para seleccionar una operación
3. **Igual**: Haz clic en = para calcular el resultado
4. **Limpiar**: Haz clic en C para limpiar todo
5. **Borrar**: Haz clic en ← para eliminar el último carácter
6. **Decimal**: Haz clic en . para agregar un punto decimal

## Colores de los botones

- **Azul**: Números (0-9 y punto decimal)
- **Naranja**: Operadores matemáticos (+, -, *, /, %)
- **Rojo**: Funciones de limpieza (C, ←)
- **Verde**: Botón de igual (=)

## Estructura del código

El código está organizado en una clase `Calculator` que maneja:
- Creación de la interfaz de usuario
- Gestión de eventos de botones
- Lógica de cálculo
- Manejo de errores

## Licencia

Este proyecto es de código abierto y está disponible para uso libre.

# Trigonometr-a
Un programa para trigonometría.

## Uso
Instala las dependencias:

```bash
pip install matplotlib numpy
```

Dibuja el seno por defecto y guarda la imagen:

```bash
python trigonometria.py --salida seno.png
```

Ejemplos adicionales:

```bash
# Coseno con amplitud 2 y frecuencia 0.5
python trigonometria.py --plot coseno --amplitud 2 --frecuencia 0.5 --salida coseno.png

# Tangente con desfase
python trigonometria.py --plot tangente --fase 0.5 --salida tangente.png

# Círculo unitario
python trigonometria.py --plot circulo --salida circulo.png
```

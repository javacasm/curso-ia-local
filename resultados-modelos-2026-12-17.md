# Comparación de modelos locales

Fecha: 17/12/2026 23:09. Contexto 4096 tokens, temperatura 0.2, máximo 260 tokens por respuesta, sin «pensamiento» interno. Mismas preguntas para todos.

| Modelo | Cargado | En GPU | Lectura mediana | Escritura mediana |
|---|---:|---:|---:|---:|
| `qwen3:8b` | 5.6 GB | 100 % | 921.4 tok/s | 22.3 tok/s |
| `qwen3:4b` | 3.2 GB | 100 % | 1238.1 tok/s | 21.9 tok/s |

> La velocidad no lo es todo: lee las respuestas y anota tu impresión de calidad (correcta, clara, inventa cosas, español natural) antes de decidir.

## qwen3:8b

### Explicación (lectura 424.9 tok/s, escritura 34.2 tok/s, 157 tokens)

**Pregunta:** Explica en español, para alguien que empieza, qué es la memoria VRAM de una tarjeta gráfica y por qué importa al ejecutar un modelo de IA en local. Máximo 150 palabras.

La VRAM (Video Random Access Memory) es la memoria dedicada de una tarjeta gráfica que se usa para almacenar y procesar datos gráficos. Al ejecutar un modelo de IA en local, la VRAM es crucial porque almacena temporalmente los datos del modelo y las entradas de la computación. Los modelos de IA, especialmente los grandes como los de lenguaje o visión, requieren mucha memoria para funcionar correctamente. Si la VRAM es insuficiente, el sistema puede ralentizarse, tener fallos o no poder ejecutar el modelo en absoluto. Por eso, una tarjeta gráfica con suficiente VRAM es esencial para un buen rendimiento al usar IA localmente.

### Razonamiento (lectura 1396.1 tok/s, escritura 25.3 tok/s, 260 tokens)

**Pregunta:** Un taller tiene 3 impresoras 3D. Cada una tarda 40 minutos en imprimir una pieza. Si hay que imprimir 10 piezas y las tres impresoras trabajan a la vez, ¿cuánto tiempo pasa hasta que están todas? Explica el razonamiento paso a paso.

Vamos a resolver el problema paso a paso.

### **Dado:**
- Hay **3 impresoras 3D**.
- Cada impresora tarda **40 minutos** en imprimir **una pieza**.
- Se necesitan imprimir **10 piezas**.
- Las impresoras trabajan **a la vez**.

---

### **Paso 1: Calcular cuántas piezas pueden imprimirse en un minuto por cada impresora.**

Cada impresora imprime una pieza en 40 minutos, por lo tanto:

$$
\text{Piezas por minuto por impresora} = \frac{1}{40} \text{ piezas/minuto}
$$

---

### **Paso 2: Calcular cuántas piezas pueden imprimirse en un minuto por las 3 impresoras juntas.**

$$
\text{Piezas por minuto por 3 impresoras} = 3 \times \frac{1}{40} = \frac{3}{40} \text{ piezas/minuto}
$$

---

### **Paso 3: Calcular cuánto tiempo se necesita para imprimir 10 piezas.**

Si las 3

### Código (lectura 936.3 tok/s, escritura 19.2 tok/s, 201 tokens)

**Pregunta:** Escribe una función en Python llamada «media» que reciba una lista de números y devuelva su media aritmética. Si la lista está vacía, debe devolver 0. Añade un ejemplo de uso.

Aquí tienes una función en Python llamada `media` que calcula la media aritmética de una lista de números. Si la lista está vacía, devuelve 0:

```python
def media(lista):
    if not lista:  # Si la lista está vacía
        return 0
    return sum(lista) / len(lista)
```

### Ejemplo de uso:

```python
numeros = [10, 20, 30, 40, 50]
print(media(numeros))  # Salida: 30.0

print(media([]))  # Salida: 0
```

### Explicación:
- La función `media` recibe una lista de números.
- Si la lista está vacía (`if not lista`), devuelve `0`.
- De lo contrario, calcula la suma de los elementos y la divide por la cantidad de elementos para obtener la media aritmética.

### Español con matices (lectura 906.4 tok/s, escritura 19.2 tok/s, 260 tokens)

**Pregunta:** Explica la diferencia entre «quedar», «quedarse» y «quedar con alguien» en español, con un ejemplo de cada uno.

En español, las palabras **"quedar"**, **"quedarse"** y **"quedar con alguien"** tienen significados diferentes, aunque a veces se usen de forma similar. A continuación, te explico la diferencia entre ellas, junto con un ejemplo de cada una:

---

### 1. **Quedar** (sin preposición)  
**Significado**:  
- **Quedar** sin preposición suele usarse para expresar que algo **se queda** o **queda en un estado**.  
- También puede usarse para expresar que algo **queda pendiente** o **no se resuelve**.

**Ejemplo**:  
- *El coche quedó dañado en el accidente.*  
  (El coche **quedó** dañado: se quedó en ese estado.)

---

### 2. **Quedarse** (con preposición)  
**Significado**:  
- **Quedarse** se usa para expresar que alguien **se queda en un lugar**, **se queda con algo** o **se queda en un estado**.  
- También se usa para expresar que algo **se queda sin algo** (como tiempo, dinero, etc.).

**E


## qwen3:4b

### Explicación (lectura 676.9 tok/s, escritura 21.9 tok/s, 260 tokens)

**Pregunta:** Explica en español, para alguien que empieza, qué es la memoria VRAM de una tarjeta gráfica y por qué importa al ejecutar un modelo de IA en local. Máximo 150 palabras.

Okay, I need to explain what VRAM is on a graphics card and why it matters for running local AI models. Let's see.

First, VRAM stands for Video Random Access Memory. It's the memory on the GPU. For someone starting out, I should keep it simple. Maybe compare it to RAM but for the graphics card.

Why does it matter for AI models? Well, AI models, especially larger ones, need a lot of memory to process data. If the VRAM is too small, the model can't fit, leading to errors or slow performance. For example, running a model like Stable Diffusion might need 8GB VRAM. If the GPU has less, it won't work well.

Wait, the user wants it in Spanish, max 150 words. Let me structure it.

Start with definition: VRAM es la memoria dedicada a la tarjeta gráfica. Then explain that when you run AI models locally, they need to store data temporarily. If VRAM is too small, the model can't load properly, causing crashes or slow speeds. Examples like small VRAM (4GB) vs. larger (16GB) for better performance.

Check the word count. Make sure it's clear for a beginner. Avoid j

### Razonamiento (lectura 1643.4 tok/s, escritura 21.8 tok/s, 260 tokens)

**Pregunta:** Un taller tiene 3 impresoras 3D. Cada una tarda 40 minutos en imprimir una pieza. Si hay que imprimir 10 piezas y las tres impresoras trabajan a la vez, ¿cuánto tiempo pasa hasta que están todas? Explica el razonamiento paso a paso.

Okay, let's see. So the problem is about a workshop with 3 3D printers. Each printer takes 40 minutes to print one piece. They need to print 10 pieces, and all three printers work at the same time. The question is, how much time passes until all 10 pieces are done?

Hmm, I need to figure out the time required. Let me think step by step.

First, if there are 3 printers working simultaneously, each can print one piece every 40 minutes. So, the rate at which they print pieces is 3 pieces per 40 minutes? Wait, no. Wait, each printer takes 40 minutes per piece. So, each printer can print 1 piece every 40 minutes. So, in 40 minutes, each printer does 1 piece. So, if all three are working, then in 40 minutes, they can print 3 pieces.

But we need to print 10 pieces. So, how many 40-minute intervals do we need?

Wait, maybe it's better to think in terms of how many pieces each printer can do in a certain time.

Let me try to model this.

Let’s denote the time as t minutes.

Each printer

### Código (lectura 1814.3 tok/s, escritura 21.8 tok/s, 260 tokens)

**Pregunta:** Escribe una función en Python llamada «media» que reciba una lista de números y devuelva su media aritmética. Si la lista está vacía, debe devolver 0. Añade un ejemplo de uso.

Okay, so I need to write a Python function called 'media' that takes a list of numbers and returns their arithmetic mean. If the list is empty, it should return 0. Also, I have to add an example of usage.

Let me think. First, the arithmetic mean is the sum of all numbers divided by the count of numbers. But if the list is empty, I can't divide by zero, so the function should check if the list is empty and return 0 in that case.

So the steps are:

1. Check if the list is empty. If yes, return 0.
2. Otherwise, calculate the sum of the list.
3. Divide the sum by the length of the list to get the mean.

Wait, but in Python, the len() function gives the number of elements. So for a list like [1, 2, 3], len is 3.

So the code would be something like:

def media(numbers):
    if len(numbers) == 0:
        return 0
    return sum(numbers) / len(numbers)

Wait, but the problem says "una lista de números". So the input is a list of numbers. The function should handle that.

Wait, but in Python, if the list is empty,

### Español con matices (lectura 832.8 tok/s, escritura 21.9 tok/s, 260 tokens)

**Pregunta:** Explica la diferencia entre «quedar», «quedarse» y «quedar con alguien» en español, con un ejemplo de cada uno.

Okay, so I need to explain the difference between "quedar", "quedarse", and "quedar con alguien" in Spanish, with an example for each. Let me think.

First, I remember that in Spanish, verbs can have different forms and uses. "Quedar" is a verb that can mean "to stay" or "to remain", but it's also used in other contexts. Wait, no, maybe "quedar" is a verb that's part of the infinitive, but in some cases, it's used with different prepositions or objects.

Wait, "quedar" is a verb that can be used in different ways. Let me recall. For example, "Quedar" can mean "to be left" or "to remain" in the sense of staying in a place. Like "El libro quedó en la mesa" (The book remained on the table). But also, "quedar" is used in the phrase "quedar bien" (to look good), but that's a different context.

Wait, the user is asking about "quedar", "quedarse", and "quedar con alguien". So maybe "quedar" here is the infinitive, "quedarse" is the reflexive form,


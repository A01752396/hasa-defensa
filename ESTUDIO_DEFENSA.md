# Estudio para la defensa HASA (Tec, Zoom, 20 min)

Entregado el 4 dic 2026: `HASA_PRESENTATION_A01752396.pdf` (26 págs.), `HASA_REPORT_EN_A01752396.pdf` (13 págs.) y `HASA_REPORTE_ES_A01752396.pdf` (14 págs.), todos en `REPORTE_FINAL`.

## Tiempo
El guion (`GUION_DEFENSA_HASA.md`) sin preguntas posibles da unas 2 770 palabras, unos 21 min a 130 palabras por minuto. Te pasas por 1 min. Las notas más largas, donde conviene recortar al hablar:
- 20 Design decisions (174 palabras)
- 13 Bench (162)
- 12 Band (159)
- 22 Limitations (158)
- 24 Future work (151)

Las 25 y 26 (referencias) no se exponen.

## Los 4 conceptos que más te pueden preguntar

**1. Cómo sale k (diapo 16).** No se despeja de una ecuación. En cada corrida se ajusta una recta F = kP + b por mínimos cuadrados a los 8 puntos de inflado (10 a 45 kPa), igual que una línea de tendencia en Excel. Mínimos cuadrados elige la k y la b que hacen más chica la suma de las distancias al cuadrado entre los puntos y la recta. La k de la tabla es el promedio de las 7 corridas.

**2. Por qué se divide entre k (diapo 18).** Los errores se miden en fuerza (N) y lo mínimo que se siente está en presión (kPa). Como F = kP, un error de fuerza ΔF equivale a una presión ΔP = ΔF ÷ k. Ejemplo: la cámara 3 tiene 1.59 N de histéresis y k = 0.569 N/kPa, o sea unos 2.8 kPa.

**3. Las 3 filas de error combinado (diapo 18).**
- Error mayor: solo el peor de los 4.
- RSS: raíz de la suma de los cuadrados. Supone que los 4 errores son independientes.
- Suma: el peor caso, los 4 al máximo al mismo tiempo. Solo pasa de 1 a 10 kPa (1.35).

Respuesta corta si sale la suma: aun en el peor caso solo se pasa a 10 kPa, por eso los niveles de agarre deben empezar arriba de unos 15 kPa.

**4. Clopper–Pearson (diapo 19).** Es el intervalo de confianza exacto para una proporción de aciertos (binomial). Con 58 de 60, el intervalo del 95 % va de 88 a 100 %. Hasta su extremo más bajo, 88 %, queda muy arriba del 25 % del azar, por eso se acepta H2. La p (≈ 1.2 × 10⁻³²) dice qué tan probable sería sacar 58 de 60 adivinando.

## Por qué se acepta H1, en 2 frases (pregunta de Tanizaki)
La ecuación de cada cámara predice la fuerza que debe dar a cada presión. La fuerza real se aleja de esa predicción por 4 errores, y si esos errores son menores que el 20 % de la presión (lo mínimo que una persona nota), la persona no distingue la fuerza real de la predicha. Por eso basta 1 ecuación por cámara.

Analogía: si una báscula se equivoca por 100 g, el error existe, pero tu cuerpo no siente 100 g, así que para ti la báscula es exacta.

## Números que debes saber y de dónde salen
| Dato | Valor | Fuente |
|---|---|---|
| Pendiente k | 0.43–0.57 N/kPa | Banco, 7 corridas por cámara |
| Fuerza a 45 kPa | 17–21 N | Banco |
| Repetibilidad de k | 0.7–1.3 % | Banco |
| Histéresis | 1.3–1.6 N, máx. 3.1 kPa | Banco |
| Error de presión del banco | 0.23 kPa | Cámara que lee el manómetro |
| JND (lo mínimo que se siente) | 20 % de P | Scherer 2025, Weber |
| Cierre del dedo, de 10 a 90 % | 0.69–0.72 s | Registro del encoder del 24 nov, 15–21 cierres por dedo |
| H2 | 58/60 = 97 %, IC 88–100 % | 5 participantes, 12 ensayos cada uno |
| Presión máxima en el brazo | 25 kPa | Firmware, P = 25 kPa · c |
| Pruebas del banco | 35 corridas, 525 pasos, 8.4 h | Banco |

## Lo que NO se midió (no digas lo contrario)
- Cuánto tarda la persona en sentir el estímulo. El "tiempo de respuesta" de 0.7 s empieza cuando el dedo ya se volvió a abrir y termina cuando el experimentador teclea la respuesta. No es un tiempo de reacción.
- El retraso entre el encoder y la presión en la cámara.
- La fuerza sobre la piel (se midió contra una placa rígida).
- El JND en el bíceps (se usó el del antebrazo y Pardo 2022 como apoyo).
- La exactitud de fábrica de los instrumentos.

## Lo que es tuyo (special effort)
- La mano de 4 dedos y el mecanismo de husillo y tuerca.
- La banda de 5 cámaras colada en 3 moldes.
- La decisión de calibrar cada cámara.
- La idea del banco con cámara que lee el manómetro.
- Usar el encoder para manejar la banda, sin sensores en la punta.
- La integración completa del sistema.

## Pendientes conocidos
- En el reporte entregado, la línea 173 tiene la cita de Sekine repetida. No se corrigió antes de entregar. Si te la señalan, es un error de formato, no de contenido.
- La prueba H2 es un piloto sin comité de ética, con 5 miembros del laboratorio, 2 de los cuales ya conocían el sistema. Ya está declarado en el reporte y en la diapo 22.

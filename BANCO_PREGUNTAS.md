# Banco de preguntas para la defensa

Marca: ✅ ya la contestó bien · 🔁 volver a preguntar (duda o respuesta floja)

## Fundamentos
1. 🔁 What is blocked force?
   > The force the chamber applies on a fixed plate when it cannot move. It is the standard measure for soft haptic actuators.
2. 🔁 What is b, and why is it not zero?
   > The force at 0 kPa. The plate already presses the chamber when it is mounted, and the chamber never empties completely.
3. 🔁 If the chamber is not linear, why one straight line?
   > H1 does not claim the chamber is linear. It claims the errors of the line are smaller than what a person can feel.
4. 🔁 Is 20 % valid on the biceps?
   > For pressure, it was not measured on the upper arm. For vibration it stays near 20 % from forearm to upper arm, so I use it as the best available value.
5. 🔁 **How do you calculate k?** (duda de Sergio)
   > In each run I fit a straight line to the 8 inflating points, 10 to 45 kPa, by least squares, like a trendline in Excel. k is the slope of that line, averaged over the 7 runs.

5b. 🔁 **How does least squares work? How did you compute it?** (duda de Sergio)
   > It picks the line that makes the sum of the squared vertical distances from the points to the line as small as possible. The slope is k = Σ(P − P̄)(F − F̄) ÷ Σ(P − P̄)², and b = F̄ − k·P̄. I computed it in Python with numpy polyfit, degree 1.

5c. 🔁 **Is polyfit a differential equation or a model?** (repaso 8 dic)
   > No. numpy polyfit degree 1 is ordinary least squares, the same as a trendline in Excel. It is a closed formula, no dynamic model or ODE.

5d. 🔁 **How is each measured point obtained?** (repaso 8 dic)
   > Each point is one pressure step held about 30 to 45 s. The force is the average of the load cell over the step without the first ~8 s, and the pressure is what the camera reads on the gauge.

5e. 🔁 **What is "k change between runs"?** (repaso 8 dic)
   > It is the standard deviation of the 7 slopes divided by their mean, the coefficient of variation. In chamber 3 it is 1.3 %, so k barely changes between runs and one equation per chamber is enough.

5f. 🔁 **Why divide by n − 1?** (repaso 8 dic)
   > Because the mean comes from the same 7 runs, so dividing by n would underestimate the spread. n − 1 is the standard correction for a small sample (Bessel), n = number of runs.

5g. 🔁 **Why is b negative?** (los datos contradicen la respuesta 2: en cámara 3 corrida 1, b = −5.2 N)
   > b is the intercept of the fitted line. I only fit from 10 to 45 kPa, so b is not a measured force at 0 kPa, it just places the line in that range.

5h. 🔁 **What is nonlinearity and why in %?** (repaso 8 dic, gráfica en estudio/no_linealidad_camara3.png)
   > It is the largest gap between the mean inflating curve of the 7 runs and its straight line, divided by the maximum force, the standard % of full scale. In chamber 3 it is 0.81 N of 21.0 N, 3.9 %, at 10 kPa.
   > (Detalle: el valor de la tabla lo calcula el software del banco con la presión pedida, la fuerza sin corregir a cero y sin los escalones con recarga del compresor.)

5i. 🔁 **How did you get the hysteresis?** (repaso 8 dic, gráfica en estudio/histeresis_camara3.png)
   > I average the 7 runs into one inflating curve and one deflating curve. At each pressure step I subtract the two forces and keep the largest difference. In chamber 3 it is 1.59 N at 30 kPa, about 2.8 kPa, the chamber pushes less when it deflates.
   > Por cámara: 1 = 1.52 N (35 kPa), 2 = 1.50 N (35), 3 = 1.59 N (30), 4 = 1.31 N (30), 5 = 1.32 N (30). Siempre a media presión, nunca en los extremos.

## Banda y banco
6. ✅ Why calibrate each chamber separately?
   > The chambers are not equal: 17 to 21 N at 45 kPa, slope 0.43 to 0.57 N/kPa. The band was cast by hand. The difference may come from casting or position, but I did not study the cause.
7. ✅ Which chamber gives the most and the least force?
   > Chamber 3, the center, 21.0 N at 45 kPa. Chamber 5, at the edge, 17.0 N and the lowest slope, 0.43 N/kPa.
8. 🔁 How did you measure pressure on the bench, and how accurate is it?
   > The regulators alone miss by about 2 kPa. A webcam reads the analog gauge and the program corrects the setting. Error 0.23 kPa on average, 0.83 kPa at most.
   > Cómo sale (8 dic): "In every step I take the camera pressure from the first third on, without the compressor refills, and compare its mean with the target. The average of all steps in the 5 chambers is 0.23 kPa, the worst is 0.83 kPa in chamber 2."
9. ✅ Was the camera there in the finger test?
   > No. In the bridge there was no camera, so the pressure on the arm was not corrected. It is a limitation.
10. ✅ Is the force on the rigid plate the force on the skin?
    > No. The force on the skin, with the strap of the worn band, was not measured. That is future work.
11. 🔁 **What is the largest error and how big?** (no la sabía)
    > Hysteresis. The chamber pushes less while deflating. 1.3 to 1.6 N, at most 3.1 kPa, below the smallest change felt at every pressure. Two lines per chamber would remove most of it.

15b. 🔁 **What is the 95 % confidence interval? Why Clopper–Pearson?** (duda de Sergio)
    > 58 of 60 is 97 %, but with only 60 trials the true rate is not exact. The interval says the true rate is between 88 and 100 %, with 95 % confidence. Clopper–Pearson is the exact interval for a proportion of hits, right or wrong answers. Even 88 % is far above 25 %, so it is not chance.

## Duras
D1. 🔁 If the real JND on the biceps were 10 %, would H1 hold?
    > No, at 10 % it would fail from 10 to 30 kPa. But touch is less precise toward the shoulder, so the JND on the biceps should be equal or larger. Measuring it with this band is the first future work.
D2. 🔁 You never tested H1 with people. How can you claim it?
    > Correct. H1 is a bench result compared with a JND from the literature. The next step is to measure the JND on the upper arm with this band.
D3. 🔁 Calibration was not used on the arm. Why one project and not two?
    > One device, one objective. H1 checks the band as an actuator, H2 checks that a person can use it. Using the H1 calibration inside the feedback is the next step.
D4. 🔁 2 participants knew the system. Bias?
    > It could. It is declared. All had the same familiarization, random order, eyes closed.
D5. 🔁 **Could they hear the motors?** (NO está en el reporte)
    > Yes, it was not controlled: no headphones or masking noise. It is a limitation, and the next test should use masking noise.

D6. 🔁 Will a person notice it in real use, with socket and moving arm?
    > Not tested. The test was at rest, without the socket. Testing in real use is part of the formal user evaluation.
D7. 🔁 **How much does it cost and weigh?** (NO está en el reporte)
    > Solo si tienes la lista de materiales: "About X USD in parts for this prototype, hand and band, without the pneumatic supply." Peso: no se midió.
D8. 🔁 **Compressor, tank and 5 regulators: that is not portable or low-cost.** (NO está en el reporte)
    > Correct. The pneumatic supply is lab equipment for this prototype. A portable supply is needed for a real prosthesis and was outside this work.

15c. 🔁 **Why 95 %? Who decides it?** (duda de Sergio)
    > It is the standard confidence level in science, a convention, not a law. Even at 99 % the interval for 58/60 starts at 85 %, still far above 25 %. (90 %: 90–99 %, 95 %: 88–100 %, 99 %: 85–100 %.)

D9. 🔁 **Shared air tank: does one chamber inflating drop the others?** (pendiente)
    > Not measured. In the test only one chamber inflated at a time, and on the bench each step started after a compressor refill, so every step began with the same tank pressure.

## Tabla de errores (diapo 18), datos de respaldo (8 dic)

Regla: cada error en N ÷ k de su cámara = kPa. Filas 2–5 = peor cámara por error (pueden ser cámaras distintas). RSS y Sum = se combinan los 4 DENTRO de cada cámara y se pone la peor cámara. "Largest error" = el mayor de las filas 2–5 ÷ 0.20·P. Por eso RSS/Sum no salen de sumar la columna (con la columna a 10 kPa daría 0.91 y 1.50).

k: Ch1 0.519, Ch2 0.540, Ch3 0.569, Ch4 0.531, Ch5 0.428 N/kPa.

10 kPa (se siente 2.0 kPa), en kPa: hyst | nl | DE | banco | RSS | Sum
- Ch1 0.17 | 0.57 | 0.30 | 0.27 | 0.72 | 1.32
- Ch2 0.63 | 1.08 | 0.21 | 0.21 | 1.29 | 2.13
- Ch3 0.58 | 1.56 | 0.34 | 0.21 | **1.71 → 0.86** | **2.70 → 1.35**
- Ch4 0.84 | 1.03 | 0.36 | 0.22 | 1.39 | 2.44
- Ch5 0.40 | 0.84 | 0.15 | 0.23 | 0.97 | 1.62
- Largest error: 1.56 (nl Ch3) ÷ 2.0 = 0.78

30 kPa (se siente 6.0 kPa):
- Ch1 2.65 | 0.27 | 0.28 | 0.27 | 2.69 | 3.48
- Ch2 2.42 | 0.55 | 0.31 | 0.21 | 2.51 | 3.49
- Ch3 2.79 | 0.73 | 0.41 | 0.21 | 2.92 | **4.14 → 0.69**
- Ch4 2.46 | 0.42 | 0.55 | 0.22 | 2.57 | 3.65
- Ch5 3.08 | 0.32 | 0.22 | 0.23 | **3.11 → 0.52** | 3.85
- Largest error: 3.08 (hyst Ch5) ÷ 6.0 = 0.51

Celda completa desde datos crudos, Ch3 a 10 kPa:
- F inflando 7 corridas: 1.26, 1.51, 1.38, 1.78, 1.55, 1.41, 1.77 N → media 1.523, DE 0.194
- F desinflando: 0.66, 0.90, 1.21, 1.40, 1.66, 1.17, 1.35 N → media 1.192
- Histéresis: 1.523 − 1.192 = 0.331 N ÷ 0.569 = 0.58 kPa
- No linealidad: recta F = 0.569·P − 5.20, P cámara 10.26 → 0.64 N, medido 1.523 → 0.887 N ÷ 0.569 = 1.56 kPa
- DE: 0.194 ÷ 0.569 = 0.34 kPa. Banco Ch3: 0.21 kPa.

T1. 🔁 **Why only the worst chamber?**
   > Each value is the worst of the 5 chambers. If the worst chamber is below 1, all chambers are below 1.
T2. 🔁 **Why is RSS not the sum of the column?**
   > The rows above can come from different chambers. I combine the 4 errors inside each chamber and show the worst one.
T3. 🔁 **How do you get the RSS row?**
   > For each chamber, the square root of the sum of the squares of the 4 errors, because they are independent. I keep the worst chamber and divide by 20 % of the pressure: 1.71 over 2 is 0.86 at 10 kPa, chamber 3.
T4. 🔁 **And the sum row?**
   > The worst case, all 4 errors at their maximum at the same time. Only chamber 3 at 10 kPa passes 1, 2.70 over 2 is 1.35, so grip levels should start above about 15 kPa.
T5. 🔁 **Why is chamber 3 so bad at 10 kPa?**
   > Its nonlinearity is 1.56 of the 2.70 kPa. At 10 kPa the chamber barely pushes and the straight line is far from the curve, it is the edge of the range.

## Control (Santos tiene doctorado en control)
16. 🔁 Is the pressure control open loop or closed loop?
    > On the bench it is closed loop: the camera reads the gauge and the program corrects the setting. On the arm it is open loop: the encoder sets the pressure, P = 25 kPa · c, and there is no pressure feedback.
17. 🔁 How good is the line fit? How repeatable is k?
    > Nonlinearity 1.9 to 3.9 % in the 5 chambers. k repeats within 0.7 to 1.3 % over the 7 runs.
18. 🔁 Why not a higher-order model?
    > H1 only needs the errors below what a person can feel. The line already meets that, so a more complex model would not change what the person feels.
19. 🔁 What is the delay from the encoder to the pressure in the chamber?
    > It was not measured. Only the finger closing time was measured, 0.69 to 0.72 s from 10 to 90 %.

11b. 🔁 **Why do you divide the errors by k?** (no la sabía)
    > The errors are measured in newtons, but the smallest change felt is in kPa. Since F = kP, a force error ΔF equals a pressure ΔP = ΔF ÷ k. Chamber 3: 1.59 N ÷ 0.569 ≈ 2.8 kPa.

11c. 🔁 **Which are the 4 errors of H1?** (creía que era softening)
    > Hysteresis, nonlinearity, the standard deviation across the 7 runs, and the bench pressure error. Softening is not one of them, it is removed by pre-cycling.
11d. 🔁 **What are the 3 rows of combined error?**
    > Largest error alone. RSS, the square root of the sum of squares, for independent errors. Plain sum, the worst case, all 4 at their maximum at once. Only the sum passes 1, at 10 kPa (1.35).

## H2
12. ✅ Did you use the H1 calibration in the finger test?
    > No. All fingers used P = 25 kPa · c, so equal pressures, not equal forces. Equal forces would need the H1 calibration, not applied in this first test.
13. ✅ Then what is the calibration for?
    > H2 only asks which finger, so equal pressures were enough. The calibration is needed to code a few force levels per finger. Future work.
14. ✅ Where were the 2 errors?
    > P01 and P04, one each. Both times the middle finger closed and the person said ring. Index and little, at the ends, were never confused.
15. 🔁 Only 5 lab participants. How can you accept H2?
    > With 60 trials the 95 % CI is 88 to 100 %. Even the lowest value is far above 25 %, so it is not chance. But it is a pilot with lab members, 2 knew the system, no ethics committee. It shows the stimuli can be told apart, not how amputees would do.

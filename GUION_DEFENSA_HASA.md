# Guion de la defensa HASA (notas de cada diapositiva)
Sacado de la versión entregada el 4 dic 2026. Texto en inglés, tal como está en las notas.

## 1. cover

Good afternoon. I am Sergio Varela. During my international research internship at the Yu Laboratory of Chiba University, in Japan, I worked on HASA, Haptic Actuation with Soft Arrays. It is a band of five soft air chambers that presses the upper arm, so the user of a prosthetic hand can feel which finger is closing. My co-authors are Pablo Aguilera, who took the anatomical measurements of the user's hand and made the first sketches, Professor Santos, my advisor at the Tec, and Professor Yu, my host advisor in Japan.

## 2. Outline

The presentation has five parts. First the introduction, with the problem, the user, how the system works and the related work. Then the fundamentals behind the two hypotheses. Then the methodology, with the hand, the band, the bench and the finger test. Then the results. And finally the discussion, with the design decisions of this work, the limitations, the conclusions and the future work.

## 3. Background

Three numbers frame the problem. First, 57.7 million people live with a traumatic amputation, and about one in five lost an upper limb. Second, many users abandon their prosthesis. In the survey of Biddiss and Chau, with 242 users, 39 percent of myoelectric users rejected it, and the lack of sensory feedback was one of the main causes, together with weight and cost. Third, feedback works. In Abd and colleagues, grasps succeeded 90.6 percent of the time with haptic feedback and vision, against 21.9 percent with vision alone. Without feedback, the user has to watch the hand all the time.

Possible question: why not vision only? Answer: the user must look at the hand all the time. Feedback frees attention and improves grasp control, as Abd and Clemente showed.

## 4. Target user and requirement

This work is part of a project to build a low-cost transradial prosthesis for one specific user, a man with a left transradial amputation. In our requirements survey he ranked function first and weight second. In Mexico the need is large. About 780 thousand people live with an amputation, more than 27 thousand new amputations happen every year, and public and charitable providers make fewer than 1500 prostheses a year. Commercial upper-limb prostheses cost between 4000 and 75000 dollars, and the cheap 3D-printed ones give no sensation. So the requirement is to tell the user, through the skin of the arm, which finger of the hand is closing, while adding little weight and cost.

Possible question: is the Mexican data old? Answer: the ANMM 2015 estimate is the most recent national figure I found in a peer-reviewed source.

## 5. How the system works

Before the details, this is the whole system in five steps. One, a finger closes: a small motor turns a lead screw and a nut moves the finger. Two, the encoder of that motor tells how much the finger is closed, from 0, open, to 1, closed. Three, a program turns that closure into a pressure, 25 kPa times c. Four, the chamber of that finger, in a band on the biceps, inflates. Five, the user feels on the arm which finger closed, without looking at the hand. The key point is that the hand itself drives the band, with no extra sensors on the fingertips.

If there is time, play the demo video here.

Timing, measured: closing from 10 to 90 percent took 0.69 to 0.72 s, mean per finger, from the encoder log of 24 November, 15 to 21 closings per finger. The pressure follows the closure, so the chamber inflates while the finger closes. The delay between the encoder and the chamber pressure, and the moment the person feels it, were not measured. In the test each stimulus closed the finger, held it 1.5 s and opened it, and the answer clock started only after the finger had opened again, so that time is not a reaction time.

## 6. Related work

Feedback that presses the skin has been done with passive air bulbs, single silicone chambers, inflatable actuators, pneumatic armbands and motor modules on the arm. Electrotactile arrays reach more sites, but with electrical stimulation instead of pressure. The gap is in the third column. Single-chamber studies characterize one actuator. Multi-site devices report perception or task results, but none calibrates the force of each channel. In this laboratory, Sekine built a watchband that presses the wrist in proportion to grasp force. This work extends that line to five chambers, one per finger, and calibrates every one of them.

Possible question: why not electrotactile like Dosen? Answer: it changes the kind of stimulus. Pressure keeps the same modality as grasp force, which is considered more natural (Antfolk 2013, Stephens-Fripp 2018).

## 7. Objective and hypotheses

My objective was to build the band, drive it from the fingers of the hand, and test it with two hypotheses.

H1 is about the band alone. One calibration equation per chamber, F equals k P plus b, each chamber with its own k and b, is enough to drive the band with errors smaller than the smallest pressure change a person can feel. If that is true, the user can never notice that the equation is not perfect. I test it on the bench, with a load cell, seven runs per chamber.

H2 is about the whole system. Through the band, a person can tell which finger closed, without looking, more often than by chance, which is 25 percent with four fingers. I test it with five people, eyes closed, twelve trials each.

Possible question: why is H1 not tested with people? Answer: the threshold of the skin was already measured in people by Scherer, so I compare my measured errors with that published value.

## 8. Blocked force of a pneumatic chamber

A soft chamber pressed against a fixed plate gives a blocked force, the usual measure for soft haptic actuators. If the contact area were constant, force would be area times pressure, a straight line like y equals m x plus b. k is the slope and equals the contact area: one newton per kilopascal is ten square centimetres. b is the force at zero pressure, because the plate already presses the chamber when it is mounted and the chamber never empties completely. In reality silicone is hyperelastic. The wall stretches and the curve bends, which is nonlinearity. It also pushes less when deflating, which is hysteresis. And new silicone softens in its first inflations, so every chamber is pre-cycled five times before measuring. H1 asks whether these errors are small enough that a person cannot feel them.

Possible question: what is blocked force? Answer: the force the actuator delivers when it cannot move, the standard quantity for soft haptic actuators.

## 9. Pressure perception on the arm

This is the key idea behind H1. The skin does not notice every change of pressure. The smallest change a person can notice is the just-noticeable difference, and it is not a fixed number. It grows with the pressure already felt. With a 1 kilo backpack you notice 100 grams more, with 10 kilos you need about 1 kilo more. That rule, a fixed percentage, is Weber's law. Scherer measured 7 kPa at 35 kPa on the forearm, which is 20 percent. I use 20 percent because it is the stricter value. The table shows what it means for the band: at 10 kPa a person feels changes from 2 kPa, at 40 kPa only from 8 kPa.

Weak point to admit: no study measured the pressure JND on the upper arm. Touch is less precise towards the shoulder (Mancini), so the JND there should be equal or larger, and for vibration Pardo found the same 20 percent on forearm, upper arm and shoulder. It was not measured with this band.

Safety: 25 kPa is about 14 times below 355 kPa, the lowest median pain threshold in Tomschi, measured on the forehead.

## 10. Design method: Pahl and Beitz

I followed the design method of Pahl and Beitz. Each phase checks something before the next one starts, which lowers the risk of the next steps. In task clarification, the requirements came from the user survey and the literature. In the conceptual design, I compared the gearmotors on a bench, tested the four fingers in a flat row, and cast one chamber and tested it by hand. In the embodiment, the palm uses the real finger lengths and angles of the user, and the five chambers are cast in one strip, with three moulds: a base that holds the strap, a joining layer and the layer with the chambers. In the detail design, I reduced the play of the joints and ran the two experiments.

Possible question: why Pahl and Beitz? Answer: it is the standard systematic design method in mechanical engineering, and it fits a prototype that is checked step by step.

## 11. Hand

The hand has four fingers, index, middle, ring and little. The thumb was out of the scope of this work. Each finger is a four-bar linkage moved by a lead screw and a nut. A Pololu Micro Metal Gearmotor HPCB 6 volt with a magnetic encoder turns the screw. The ESP32 reads the encoders and decides how each finger moves, the PCA9685 board turns those commands into PWM signals that set the motor speed, and the DRV8833 H-bridges deliver the current in both directions, to close and open. The finger lengths and the angles between metacarpals come from the user's sound right hand, from scaled photographs checked with a caliper, mirrored for the left hand. Pablo Aguilera took those anatomical measurements and made the first sketches. I designed the hand, the lead-screw drive and the palm. The parts are 3D printed only for prototyping.

Result to mention if asked: closing from 10 to 90 percent takes 0.69 to 0.72 s. The available lead screws have an irregular thread, and the index nut jammed once, which is why the test closes the fingers to 90 percent.

## 12. From a single chamber to the 5-chamber band

The band started as a single chamber cast in a three-part printed mould. The mould went through 13 versions until the wall reached 2 millimetres. On a manual bench, reading the gauge by eye, 3 single chambers already followed a straight line between 10 and 45 kPa, with 0.30 to 0.35 newtons per kilopascal. The final band repeats that chamber five times in one strip, one per finger, and keeps its size. It was cast in three moulds: a base that holds the velcro strap, a joining layer, and the layer with the five chambers, soft Dragon Skin 10 on a stiffer Dragon Skin 30 base. One chamber taken to failure broke above 60 kPa at the tube, not at the wall, so the bench limit is 45 kPa and the band is limited to 25 kPa on the arm. Reading the gauge by eye was too coarse to calibrate, and that is why I built the automated bench.

## 13. Automated characterization bench

The chamber pushes against a fixed, levelled plate on a load cell, which measures its blocked force, and a PowerLab data acquisition system records it at 1 kHz. The problem was the pressure. The proportional regulators of the module do not give the pressure they are set to. At low pressure they do not respond, and the same setting gives a few kPa more or less depending on whether the pressure is rising or falling, about plus or minus 2 kPa. That is as much as the smallest change felt at 10 kPa. So a webcam reads the needle of the pressure gauge and the program corrects the setting until the gauge shows the target. That brought the error down to 0.23 kPa on average. Each chamber followed the same protocol: leak check, five pre-cycles, seven runs from 10 to 45 and back in 5 kPa steps, and a holding check. In total 35 runs, 525 steps and 8.4 hours of recording.

Possible question: is the 0.23 kPa absolute? Answer: no, it is measured against the camera reading. The makers' specifications of the instruments were not added.

## 14. Setup and finger identification test

This is the complete system. The hand, its controller, the five-channel pressure module, the band, the gauge and the test interface, and on the right the band on the biceps. A program reads the position of each finger from its encoder, turns it into a closure c between 0 and 1, and sets the pressure of that finger's chamber to 25 kPa times c. All chambers get the same pressure, not the same force. Equal forces would need the H1 calibration, which was not applied in this first test.

For H2, five lab members wore the band on the left biceps. The hand stayed in view, so it was hidden only by closing the eyes. After a familiarization round with the eyes open, each finger closed to 90 percent, about 22 kPa, three times, in random blocks of four, twelve trials. The participant named the finger or said nothing. Chance is 25 percent. I analysed it with a binomial test and a Clopper–Pearson 95 percent confidence interval. It is a pilot with verbal consent, no ethics review and no personal data.

Clopper–Pearson, if asked: it is the exact 95 percent confidence interval for a success rate. It uses the binomial distribution directly, the same one as the coin-flip test, instead of approximating it with a normal curve. That matters here because there are only 60 trials and the result is close to 100 percent, where the normal approximation fails and can even give limits above 100 percent. With 58 right out of 60, the interval goes from about 88 to 100 percent. In plain words: if the test were repeated many times, the true accuracy would fall in that range 95 percent of the time. Even the lowest value, 88 percent, is far above the 25 percent of chance.

## 15. Force–pressure response

Left, the force against the pressure read by the camera, mean of seven runs per chamber, while inflating. All five chambers follow a straight line. The slope is 0.43 to 0.57 newtons per kilopascal and it barely changes between runs, 0.7 to 1.3 percent, so it is the most repeatable value. At 45 kPa each chamber pushes 17 to 21 newtons. The largest distance from the straight line is 1.9 to 3.9 percent of that force. Right, the center chamber pushes hardest and the force drops towards the edges. This may come from the position in the band or from casting differences. The cause was not studied.

Possible question: why does the line not go through zero? Answer: b comes from the mounting preload and the air left in the chamber. It moves between runs, so each run is aligned to the median intercept, which does not change the slope.

## 16. Characterization of the 5 chambers

This is the same table as in the report. For each chamber: the slope k, how much k changes between the 7 runs, the force at 45 kPa, the nonlinearity and the hysteresis. k repeats within 0.7 to 1.3 percent, so it is the most repeatable value. The center chamber pushes hardest and chamber 5 least.

Possible question: how is k obtained? Answer: k is not solved from one equation. For each run, a straight line F = kP + b is fitted by least squares to the 8 inflating points from 10 to 45 kPa, the same as a trend line in Excel. Least squares chooses the k and b that make the sum of the squared distances between the points and the line as small as possible. The k in the table is the mean of the 7 runs, and k var. is how much it changes between runs, the coefficient of variation. b is found in the same fit.

## 17. Hysteresis and test of H1

Here is the test of H1. The first 5 panels show each chamber inflating and deflating. The last panel shows the hysteresis of each chamber, the difference between inflating and deflating, converted to kPa, against the black line, the smallest change a person can feel, 20 percent of the pressure. Hysteresis is the largest error, 1.3 to 1.6 newtons, at most 3.1 kPa. It stays almost constant above 15 kPa, while the smallest change felt keeps growing. The table takes, at each pressure, the worst of the four errors in the worst chamber, and divides it by the smallest change felt. The ratio is always below 1. The tightest point is 10 kPa, ratio 0.78, where the nonlinearity is largest because the chamber has only just started to press the plate. That is why grasp levels should start above about 15 kPa.

Possible question: hysteresis is a force, why in kPa? Answer: dividing by k gives the equivalent pressure, so it can be compared directly with the published threshold. Converting the threshold to newtons gives the same conclusion.

## 18. Why H1 is accepted

This slide answers the question of how the equation, the hysteresis and the JND connect. Step one, the calibration equation of each chamber predicts the force it should push at each pressure. Step two, the real force differs from that prediction by four errors: hysteresis, nonlinearity, the spread between runs and the bench pressure error. I divide each one by k to express it in kPa. Step three, I compare them with the smallest change a person can feel, 20 percent of the pressure. If the error is smaller, the person cannot tell the real force from the predicted one, so the equation is good enough, and that is exactly what H1 says.

The four errors act at the same time, so I also combined them. As independent errors, with the root of the sum of squares, they stay below the smallest change felt everywhere, worst 0.86 at 10 kPa. Even adding them as if all reached their maximum at once, they stay below from 15 kPa up and pass it only at 10 kPa in three of five chambers.

Analogy: if a scale is wrong by 100 grams, the error exists, but your body cannot feel 100 grams, so for you the scale is exact.

Is the equation necessary? Yes. Without it, a pressure would not tell how much force each chamber gives. Could it be better? Yes, two lines per chamber, one for inflating and one for deflating, would remove most of the hysteresis, but the person would not feel the difference.

Why divide by k: the errors are measured as forces, in newtons, but the smallest change felt is a pressure, in kPa. From F = kP, a force difference ΔF corresponds to a pressure difference ΔP = ΔF ÷ k. Example: chamber 3 has 1.59 N of hysteresis and k = 0.569 N/kPa, so about 2.8 kPa.

The 3 rows: the largest error alone, the RSS, which is the square root of the sum of the 4 errors squared and assumes they are independent, and the plain sum, the worst case where all 4 reach their maximum at the same time.

## 19. Finger identification and test of H2

Each row is the finger that actually closed and each column is the finger the person named, so the dark diagonal holds the right answers. Index 15 of 15, middle 13 of 15, ring 15 of 15, little 15 of 15. The only two errors are the light squares: twice the middle finger closed and the person said ring, its neighbour. Nobody said nothing, so every stimulus was felt. In total 58 of 60, 97 percent, against 25 percent by chance. The 95 percent confidence interval, by the Clopper–Pearson method, goes from 88 to 100 percent, so even its lower end is far above chance, and H2 is accepted. Individual accuracy was 92 to 100 percent, comfort 4 to 5 and clarity 3 to 5 out of 5. Two participants already knew the system, so this is a pilot.

Possible question: is this enough people? Answer: it is a pilot with lab members. It shows the band gives distinguishable stimuli, not how amputees would identify them. A formal ethics-approved study is the next step.

Comfort and clarity were rated from 1, worst, to 5, best.

## 20. Design decisions of this work

This table is what I added that sets this system apart from the related work. First, the finger is a four-bar linkage driven by a lead screw and a nut. Linkages are preferred when the finger must be durable under high forces, and commercial hands use rigid drives too: worm gears in the i-Limb Quantum, the VINCENTevolution3 and the Ability Hand, and a screw and nut in the Ottobock Bebionic3, as in this work. Second, because the nut moves along the screw as the finger closes, the motor encoder already measures the closure, so the band needs no fingertip sensors. Third, five chambers in one strip, cast in three moulds, each the same size as the tested single chamber. Fourth, the camera in the bench loop, because the regulators alone missed by about 2 kPa, as much as the smallest change felt at 10 kPa. Fifth, every channel calibrated in force, seven runs each, which no multi-site device in the literature reports. And sixth, the full loop tested with the band on the arm.

Where the closing time comes from: the encoder log of 24 November, 15 to 21 closings per finger, time from 10 to 90 percent of the closure, mean per finger 0.69 to 0.72 s.

Possible question: did you change the design to make it more linear? Answer: no. The chamber kept the size of the tested single chamber. The linearity was measured, not designed in. Changing size and spacing is future work.

## 21. Comparison with previous work

First, the force. Each chamber gives 0.43 to 0.57 newtons per kilopascal, around the 0.47 of Scherer's inflatable actuator, and more than Huaroto's chamber, about 0.18. The watchband made earlier in this lab gave about 15 newtons at 600 kPa. The cast chambers give 17 to 21 newtons at 45 kPa, about thirteen times less pressure, which makes the pressure source simpler and safer. None of these works calibrates every channel.

Second, the calibration. One equation per chamber is enough for what a person can feel, but it is not exact. Hysteresis is the largest error, and a single line cannot remove it because it does not know whether the pressure is rising or falling. If force levels are coded per finger, the first improvement is two lines per chamber.

Third, perception. The only errors were between the middle and ring fingers, two neighbouring chambers. Berkovic saw the same blurring between neighbouring modules on the upper arm, and Dosen between neighbouring electrodes. Between 10 and 45 kPa a person could notice about eight steps, but recognizing a level without reference is harder. Sekine got 92 to 97 percent with three levels and 66 to 71 with five, so about three levels per finger is realistic.

## 22. Limitations

These are the limitations, grouped by part of the system. On the band, there is only one, cast by hand, so the chambers differ. Some air stays in them at 0 kPa. Their positions are fixed in the strip. And the regulators do not give exactly the set pressure, which the camera corrected on the bench but not in the bridge, where output 2 was left out. On the measurement, the force was measured against a rigid plate, not on skin, and the smallest change felt comes from the forearm. Only the output with the gauge was characterized, and only the variation between runs was evaluated. On the hand and the test, there is no thumb, the fingers closed one at a time, the band reports how much each finger is closed and not how hard it grasps, and the perception test was a pilot with five lab members, two of whom knew the system, without ethics review.

## 23. Conclusions

To conclude. I designed a four-finger low-cost prosthetic hand prototype and a five-chamber pneumatic band with the method of Pahl and Beitz. Every chamber was measured seven times on an automated bench. H1 is accepted: a straight line describes every chamber, with 0.43 to 0.57 newtons per kilopascal, and its errors stay below the smallest pressure change a person can feel, so the band gives correct pressure feedback. H2 is accepted in a pilot: five lab members named the finger that closed in 97 percent of the trials, against 25 percent by chance, and both errors were between the middle and ring fingers. What sets this work apart is that every channel is calibrated in force, and the band is driven by the encoders of the hand, without fingertip sensors.

## 24. Future work and further experiments

Future work follows from the limitations. On the band, measure the force on the skin with the strap of the worn band, and measure the smallest change felt on the upper arm with this band. Improve the casting, and compare other chamber sizes and a wider spacing between the middle chambers, where both errors of the pilot happened. On the feedback, the band could code combinations of fingers or a few force levels per finger, not only which finger closed. A second calibration line per chamber, for deflating, would remove most of the hysteresis. Fingertip force sensors would let the band report grasp force. And a formal study, approved by an ethics committee and including people with transradial amputation, should test identification with and without vision and the effect on grasping. On the hand, the thumb, better lead screws, a 3D scan of the user's hand, and myoelectric or force-myography control.

Thank you very much. I am happy to answer your questions.

Quick answers to have ready. Why pressure and not vibration? Same kind of stimulus as grasp force, considered more natural (Antfolk 2013, Stephens-Fripp 2018). Why the biceps? The socket covers the forearm, and there is space for five chambers. The JND there was not measured, that is a limitation. Why 25 kPa? Enough force, about 14 times below the lowest pain threshold reported. Why seven runs? Enough to estimate repeatability per chamber within the time on the bench. What did AI do? It wrote code under my direction and helped with LaTeX formatting. Design, building, experiments and decisions are mine.

## 25. References

Full list of the works cited in this presentation, in IEEE format, the same as in the report. Datasheets are listed last.

## 26. References

Full list of the works cited in this presentation, in IEEE format, the same as in the report. Datasheets are listed last.

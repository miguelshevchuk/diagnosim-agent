# sterman-business-dynamics-cap07-dynamics-of-stocks-and-flows

Fuente: pdf/sterman-business-dynamics-cap07-dynamics-of-stocks-and-flows.pdf (32 páginas). Texto extraído automáticamente.

---

7
Dynamics of Stocks and Flows



           Nature laughs at the dificulties of integration.
                                                     -Pierre-Simon de Laplace (1749-1827)

           The successes of the differential equation paradigm were impressive and
           extensive. Many problems, including basic and important ones, led to
           equations that could be solved. A process of self-selection set in, wheveby
           equations that could not be solved were automatically of less interest than
           those that could.
                                                                -Ian   Stewart (1989, p. 39).



      Chapter 6 introduced the stock and flow concept and techniques for mapping the
      stock and flow networks of systems. This chapter explores the behavior of stocks
      and flows. Given the dynamics of the flows, what is the behavior of the stock?
      From the dynamics of the stock, can you infer the behavior of the flows? These
      tasks are equivalent to integrating the flows to yield the stock and differentiating
      the stock to yield its net rate of change. For people who have never studied calcu-
      lus, these concepts can seem daunting. In fact, relating the dynamics of stocks and
      flows is actually quite intuitive; it is the use of unfamiliar notation and a focus on
      analytic solutions that deters many people from study of calculus.
            What if you have a strong background in calculus and differential equations?
      It is generally not possible to solve even small models analytically due to their high
      order and nonlinearities, so the mathematical tools many people have studied are
      of little direct use. If you have more mathematical background you will find this
      chapter straightforward but should still do the graphical integration examples and
      challenges to be sure your intuitive understanding is as solid as your technical

                                                                                                231
232         Part I1 Tools for Systems Thinking


            knowledge. Modelers, no matter how great or small their training in mathematics,
            need to be able to relate the behavior of stocks and flows intuitively, using graphi-
            cal and other nonmathematical techniques. The chapter also illustrates how stock
            and flow dynamics give insight into two important policy issues: global warming
            and the war on drugs.

7.1   RELATIONSHIP BETWEEN STOCKS AND FLOWS
            Recall the basic definitions of stocks and flows: the net rate of change of a stock is
            the sum of all its inflows less the sum of all its outflows. Stocks accumulate the net
            rate of change. Mathematically, stocks integrate their net flows; the net flow is the
            derivative of the stock.

            7.1 .I      Static and Dynamic Equilibrium
            A stock is in equilibrium when it is unchanging (a system is in equilibrium when
            all its stocks are unchanging). For a stock to be in equilibrium the net rate of
            change must be zero, implying the total inflow is just balanced by the total outflow.
            If water drains out of your tub at exactly the rate it flows in, the quantity of water
            in the tub will remain constant and the tub is in equilibrium. Such a state is termed
            a dynamic equilibrium since the water in the tub is always changing. Static equi-
            librium arises when all flows into and out of a stock are zero. Here not only is the
            total volume of water in the tub constant, but the tub contains the same water, hour
            after hour. The number of members of the US senate has been in dynamic equilib-
            rium since 1959 when Hawaii joined the union: the total number of senators re-
            mains constant at 100 even as the membership turns over (albeit slowly). The stock
            of known Bach cantatas is in static equilibrium since we are unlikely to lose the
            ones we know of, the odds of discovering previously unknown cantatas are remote,
            and Bach can’t write any new ones.

            7.1.2 Calculus without Mathematics
            To understand dynamics, you must be able to relate the behavior of the stocks and
            flows in a system. Given the flows into a stock, what must the behavior of the
            stock be? Given the behavior of the stock, what must the net rate of change have
            been? These questions are the domain of the calculus. Calculus provides rules to
            answer these questions mathematically provided you can characterize the behavior
            of the stocks or flows as mathematical functions. Calculus is one of the most beau-
            tiful and useful branches of mathematics but one far too few have studied. Happily,
            the intuition behind the relationship between stocks and flows is straightforward
            and does not require any mathematics. If you are shown a graph of the behavior of
            the flows over time, you can always infer the behavior of the stock. This process is
            known as graphical integration. Likewise, from the trajectory of the stock you can
            always infer its net rate of change, a process known as graphical diflerentiation.
            Integration and differentiation are the two fundamental operations in the calculus.
            Table 7-1 provides the definitions graphically and in plain language.
                 The amount added to a stock during any time interval is the area bounded by
            the curve defining its net rate of change. Why? Consider the bathtub metaphor
                        Chapter 7 Dynamics of Stocks and Flows                                              233


TABLE 7-1     Integration and differentiation: definitions and examples

                   Integration                                                      Differentiation
 Stocks accurriulate or integrate their net flow.         The slope of a line tangent to any point of the
 The quantity added to a stock over any interval          trajectory of the stock equals the net rate of
 is the area bounded by the graph of the net rate         change for the stock at that point. The slope of
 between the start and end of the interval. The           the stock trajectory is the derivative of the stock.
 final value of Ihe stock is the initial value plus the   In the example below, the slope of the stock
 area under the net rate curve between the initial        trajectory at time t, is R1, so the net rate at ti =
 and final times.                                         R1.At time t2, the slope of the stock is larger, so
 In the example below, the value of the stock at          the net rate at t, = R2 is greater than R1. The
 time tl = Si. E\dding the area under the net rate        stock rises at an increasing rate, so the net rate
 curve between times tl and t2 increases the              is positive and increasing.
 Stock to S2.
                Change in Stock                                       h

                                                                   R,
                                                              t;;g
                                                              CT-
                                                                 Q)




                                                                 Q)            R,
                                                              = S
                                                                v



                                                                                0

     n                                                                n

     e
      u)
        s,                                                            .-cCu)
      c                                                                S
      S                                                               U
     v
     Y                          /              in Stock               Y
                                                                       8
                                          ~




     0
     B s,         ./.                     I          -7
                                               .......
                                                                      3i
     v)



                        tl                t2




                         again. How much water is added to the tub in any time interval, such as between
                         time tl and t, in Table 7-l? Divide the entire interval into a number of smaller seg-
                         ments, each small enough that the net flow of water is not changing significantly
                         during the segment (Figure 7-1). The length of each segment is called “dt” for
                         “delta time.” How much water flows in during each small interval of duration dt?
                         The quantity added is the net flow during the interval, say R, multiplied by
                         the length of the interval, that is, the area of the rectangle dt periods wide and
                         R unitslperiod high:
                             Quantity added during interval of length dt =      R     * dt
                                              (Units)                    = (UnitsRime) (Time)           (7-1)
                         Note the units of measure: The flow in units per time, accumulated for a period of
                         time yields the quantity added to the stock.
                             To use a concrete example, suppose tl = 1 minute and t2 = 2 minutes. The
                         question is how much water flows into the tub during that minute. Divide the
234                     Part I1 Tools for Systems Thinking


FIGURE 7-1                                             I
Graphical
integration
Divide time into
small intervals of
length dt. Each
rectangle repre-
sents the amount
added during the
interval dt, assum-
ing the net rate Ri
at that time re-
mains constant
during the interval.
The area of each
rectangle is Ridt.
The total added to
the stock between
t, and t2 is then the   minute up into six 10-second intervals and assume the flow is constant throughout
sum of the areas        each of these intervals. If at the start of the first interval the flow was 6 liters per
of the rectangles.
                        minute (that is, 0.1 liters/second), then the amount added would be (0.1 literdsec-
Dividing time into
                        ond)(lO seconds) = 1 liter. At the start of the second 10-second interval, the flow
smaller increments
increases the           has increased, perhaps to 7 literdminute, or about 0.117 literdsecond. The area of
accuracy of the         the second rectangle is then 1.17 liters. Calculating the area of all six rectangles
approximation.          and adding them together gives an approximation of the total volume of water
                        added during the minute. The approximation isn't perfect because the net flow is
                        actually changing during each 6-second interval. In Figure 7-1, the flow is actually
                        rising, so the calculated value of the stock will be too small. To increase the accu-
                        racy of the approximation, simply divide time into even finer intervals, increasing
                        the number of rectangles. Computer simulations integrate the stocks in the model
                        in precisely this fashion; the modeler must choose the time step dt so that the ap-
                        proximation is acceptable for the purp0se.l In the limit, as the time interval be-
                        comes infinitesimal, the sum of the areas of all the rectangles becomes equal to the
                        total area under the net rate curve. Calculus provides formulas that give the exact
                        area under the net rate-provided the net rate can be expressed as a certain type of
                        mathematical function. But whether the net rate can be integrated analytically or
                        not, the amount added to a stock is always the area under the net rate. Graphical in-
                        tegration is the process of estimating that area from a graph of the net rate.

                        7.1.3       Graphical Integration
                        To illustrate graphical integration, consider the most basic stock and flow system:
                        a single stock with one inflow and one outflow. Assume the flows are exogenous-
                        there are no feedbacks from the stock to either flow. Suppose the outflow from the


                            'The procedure described above is known as Euler integration and is the most commonly used
                        method for numerical simulation. Other methods such as Runge-Kutta integration use more sophis-
                        ticated methods to estimate the area and select the timt step. See Appendix A.
                     Chapter 7 Dynamics of Stocks and Flows                                                235



FIGURE 7-2
Graphical
integration:
example
While the rate
steps up and steps
down, the stock
rises and remains
at a higher level.                                    400   7
Note the different
units of rneasure
for the rate and
stock.

                                                         0 '        I       I       I
                                                           0     10     20    30
                                                               Time (seconds)


                     stock is zero. Suppose also that the inflow to the stock follows the pattern shown
                     in Figure 7-2. The inflow begins at zero. At time 10 the inflow suddenly increases
                     to 20 unitdsecond, remains at that level for 10 seconds, then steps back down to
                     zero. If the initial level of the stock is 100 units, how much is in the stock at time
                     30, and what is the behavior of the stock over time?
                          Table 7-2 shows the steps involved in graphical integration. Applying these
                     steps to Figure 7-2, first make a set of axes for the stock, lined up under the graph
                     for the flows. Next calculate the net rate. Since there is only one inflow and one
                     outflow, and since the outflow is zero at all times, the net rate of change of the
                     stock (Total Inflow - Total Outflow) simply equals the inflow. Initially, the stock
                     has a value of 100 units. Between time 0 and time 10, the net flow is zero units/
                     second, so the stock remains constant at its initial value. At time 10, the net rate
                     jumps to 20 unitshecond and remains there for 10 seconds. The amount added is
                     the area under the net rate curve (between the net rate curve and the zero line).
                     Since the rate is constant, the area is a rectangle 20 unitshecond high and 10 sec-
                     onds long, so the stock rises by 200 units, giving a total level of 300 units by time
                     20. Because the net rate is positive and constant during this interval, the stock rises
                     linearly at a rate 20 unitshecond (the slope of the stock is 20 units/second).
                          At time 20, the inflow suddenly ceases. The net rate of change is now zero and
                     remains constant, and the stock is again unchanging, though now at the level of
                      300 units.
                          Note how the process of accumulation creates inertia: though the rate rises and
                     falls back to its original level, the stock does not return to its original level. Instead,
                     it remains at its maximum when the net rate falls back to zero. In this fashion,
                     stocks provide a memory of all the past events in a system. The only way for the
                     stock to fall is for the net rate to become negative (for the outflow to exceed the in-
                     flow). Note also how the process of accumulation changed the shape of the input.
                     The input is a rectangular pulse with two discontinuous jumps; the output is a
                      smooth, continuous curve.
236                  Part I1 Tools for Systems Thinking


TABLE 7-2
                      1. Calculate and graph the total rate of inflow to the stock (the sum of all
Steps in graphical
                         inflows). Calculate and graph the total rate of outflow from the stock (the
integration
                         sum of all outflows).
                      2. Calculate and graph the net rate of change of the stock (the total inflow less
                         the total outflow).
                      3. Make a set of axes to graph the stock. Stocks and their flows have different
                         units of measure (if a stock is measured in units its flows are measured in
                         units per time period). Therefore stocks and their flows must be graphed on
                         separate scales. Make a separate graph for the stock under the graph for
                         the flows, with the time axes lined up.
                      4. Plot the initial value of the stock on the stock graph. The initial value must
                         be specified; it cannot be inferred from the net rate.
                      5. Break the net flow into intervals with the same behavior and calculate the
                         amount added to the stock during the interval. Segments might be intervals
                         in which the net rate is constant, changing linearly, or following some other
                         pattern. The amount added to or subtracted from the stock during a
                         segment is the area under the net rate curve during that segment. For
                         example, does the net flow remain constant from time t, to time t,? If so,
                         the rate of change of the stock during that segment is constant, and the
                         quantity added to the stock is the area of the rectangle defined by the net
                         rate between t, and tp. If the net rate rises linearly in a segment, then the
                         amount added is the area of the triangle. Estimate the area under the net
                         rate curve for the segment and add it to the value of the stock at the start of
                         the segment. The total is the value of the stock at the end of the segment.
                         Plot this point on the graph of the stock.
                      6. Sketch the trajectory of the stock between the start and end of each
                         segment. Find the value of the net rate at the beginning of the segment.
                         Is it positive or negative? If the net flow is positive, the stock will be
                         increasing at that time. If the net flow is negative, the stock will be
                         decreasing. Then ask whether it is rising or falling at an increasing or
                         decreasing rate, and sketch the pattern you infer on the graph.
                         If the net rate is positive and increasing, the stock increases at an
                         increasing rate (the stock accelerates upward).
                         If the net rate is positive and decreasing, the stock increases at a
                         decreasing rate (the stock is decelerating but still moving upward).
                         If the net rate is negative and its magnitude is increasing (the net rate is
                         becoming more negative), the stock decreases at an increasing rate.
                         If the net rate is negative and its magnitude is decreasing (becoming less
                         negative), the stock decreases at a decreasing rate.
                      7. Whenever the net rate is zero, the stock is unchanging. Make sure that
                         your graph of the stock shows no change in the stock everywhere the net
                         rate is zero. If the net rate remains zero for some interval, the stock
                         remains constant at whatever value it had when the net rate became zero.
                         At points where the net rate changes from positive to negative, the stock
                         reaches a maximum as it ceases to rise and starts to fall. At points where
                         the net rate changes from negative to positive, the stock reaches a
                         minimum as it ceases to fall and starts to rise.
                      8. Repeat steps 5 through 7 until done.
                          Chapter 7 Dynamics of Stocks and Flows                                            237



FIGURE 7-3 The accumulation process creates delays.
Note the me-quarter cycle lag between the peaks of the net flow and the peaks of the stock.




                200


                150
          c,
          .
          S

          E
          .-C
          u)
          5.,
                100

          3
          v
                50
          -z
          u)



          L      o

                -50



                600




                400
                      0     3     6    9 1 2                   24                  36                 48
                                                         Time (months)



                               Now consider the flows specified in the top panel of Figure 7-3. The outflow
                          is constant at 100 unitdmonth, but the inflow fluctuates around an average of 100
                          with a period of 12 months and an amplitude of +50 unitdmonth. At the start, the
                          inflow is at its maximum. Assume the initial value of the stock is 500 units.
                               Since the outflow is constant, the net inflow is a fluctuation with amplitude
                          F50 unitdmonth and a mean of zero. The stock begins at its initial value of 500
                          units, but since the inflow is at its maximum, the stock initially rises with a slope
                          of 50 unitdmonth. However, the net flow falls over the first 3 months, so the stock
                          increases at a decreasing rate. At month 3 the net flow reaches zero, then goes neg-
                          ative. The stock must therefore reach a maximum at month 3 . The amount added
                          to the stock in the first 3 months is the area under the net rate curve. It is not easy
238   Part I1 Tools for Systems Thinking


      to estimate the area from the graph because the net rate curve is constantly chang-
      ing. You could estimate it by approximating the area as a set of rectangles, as de-
      scribed above, though this would take time. Using simulation to carry out the
      accumulation shows that a little less than 100 units are added to the stock by the
      time the net rate falls to zero at month 3.
           From month 3 to month 6, the net rate is negative. The stock is therefore
      falling. Just after month 3, the net rate is just barely negative, so the rate of decline
      of the stock is slight. But the magnitude of the net rate increases, so the stock falls
      at an increasing rate. At 6 months, the net rate has reached its minimum (most neg-
      ative) value of -50 unitslmonth. The stock is declining at its maximum rate; there
      is an inflection point in the trajectory of the stock at month 6.
           How much did the stock lose between month 3 and month 6? Assuming the
      fluctuation in the net rate is symmetrical, the loss just balanced what was gained in
      the first 3 months, reducing the stock back to its initial level of 500 units.
           From month 6 to month 9, the net flow remains negative, so the stock contin-
      ues to fall, but now at a decreasing rate. By month 9 the net flow again reaches
      zero, so the stock ceases to fall and reaches its minimum. Again using the assump-
      tion of symmetry, the quantity lost from months 6 to 9 is equal to the quantity lost
      from months 3 to 6, so the stock falls to a level just above 400 units.
           From months 9 to 12 the net flow is positive, so the stock is rising. During this
      time the net rate rises, so the stock increases at an increasing rate, ending with a
      slope of 50 unitdmonth as the net rate reaches its maximum. Again, the stock gains
      the same amount, recovering its initial level of 500 units exactly at month 12. Be-
      yond month 12 the cycle repeats.
           The example illustrates the way in which the process of accumulation creates
      delays. The input to the system is a fluctuation with a 12-month period reaching its
      peak at time = 0, 12, 24, . . . months. The stock, or output of the system, also fluc-
      tuates with a 12-month period but lags behind the net inflow rate, reaching its
      peaks at t = 3, 15, 27, . . . months. The lag is precisely one-quarter cycle. The lag
      arises because the stock can only decrease when the net flow is negative. If the net
      flow is positive and falls to zero, the stock increases and reaches its maximum.

      Analytical Integration of a Fluctuation
      The example in Figure 7-3 can be made precise using a little basic calculus. The
      stock S is the integral of the net rate R. Assuming the net flow is a cosine with pe-
      riod 12 months and amplitude 50 units/month, R = 50cos(2d12), then

              J         J                                 + S,
         S = Rdt = 50cos(2~t/12)dt= 50(12/21~)sin(2.rrt/12)                           (7-2)

      The stock follows a sine wave with the same period and amplitude (12/2~r)times
      that of the net flow. The delay caused by the accumulation process is easily seen
      since sin(0) = cos(@- d 2 ) :
                                        d 1~21 2+) S,
         S = 5 0 ( 1 2 / 2 ~ ) ~ 0 ~ ( 2-                                             (7-3)
      The stock follows the same trajectory as the net flow but with a phase lag of d 2
      (one-quarter cycle). Equation (7-2) also shows that the amplitude of the stock is
      (50 unitdmonth) * (12 months/2~)= 96 units, so the stock fluctuates between
      about 404 and 596, as seen in the figure.
Chapter 7 Dynamics of Stocks and Flows                                              239




7.1.4      Graphical Differentiation
The inverse of integration is differentiation, the calculation of the net rate of
change of a stock from its trajectory. Given a graph of a stock, it is always possi-
ble to infer the net rate of change and plot it. As in the case of integration, there are
analytic methods to calculate the net rate of a stock if the function describing the
stock’s path is known. However, in most dynamic models no analytic function for
the stocks is known, so you must develop the skill of graphical differentiation.
     Graphical differentiation is straightforward. Simply estimate the slope of the
stock at each point in time and plot it on a graph of the net rate. Figure 7-5 provides
an example.
240                Part I1 Tools for Systems Thinking


FIGURE 7-5        2000
Graphical
differentiation
                  1750


                  1500


                  1250


                  1000
                                             5 weeks                     5 weeks




                                                        Time (weeks)


                        The initial stock is 2000 units. For the first 10 weeks the stock declines lin-
                   early, so the net rate during this interval is negative and constant. The stock falls
                   from 2000 to 1000 units in 10 weeks, so the net rate (the slope of the stock) is
                   - 100 unitdweek. At week 10 the stock suddenly starts increasing. Drawing a line
                   tangent to the stock curve at time 10 gives an estimate of the slope of 200 units/
                   week. The net rate therefore steps up from - 100 unitdweek the instant before the
                   start of week 10 to +200 unitdweek just after it starts. From weeks 10 to 20 the
                   stock increases at a decreasing rate, so the net rate is positive but falling. At time
                   20 the stock reaches a maximum so the net rate is zero. There are no kinks or
                   bumps in the stock trajectory, implying a steady, linear decline in the net rate from
                   200 units/week in week 10 to zero in week 20. From week 20 to week 30 the stock
                   is falling. By week 30 it is falling rapidly; the slope of a line tangent to the stock
                   trajectory at week 30 has a slope of -200 unitdweek. Again, there are no kinks in
                   the trajectory, so the net rate declines linearly from zero in week 20 to -200 units/
                   week in week 30. At week 30 the stock suddenly stops changing and remains con-
                   stant afterwards. The net rate suddenly steps up from -200 to zero unitdweek and
                   remains at zero thereafter.
                        Graphical differentiation of a stock reveals only its net rate of change. If the
                   stock has multiple inflows and outflows it is not possible to determine their
            Chapter 7 Dynamics of Stocks and Flows                                             241


            individual values from the net rate alone: a firm’s stock of cash remains constant
            whether revenues and expenditures both equal $1 million per year or $1 billion
            per year.




7.2   SYSTEM DYNAMICS IN ACTION: GLOBAL WARMING
             Much of the power of the system dynamics perspective comes from understand-
             ing how the process of accumulation creates dynamics, even before considering
             the feedbacks coupling the stocks and their flows. To illustrate, consider global
             warming.
                  Is the earth warming? Is the warming caused by emissions of greenhouse gases
             (GHGs) caused by human activity? How much warming is likely over the next
             century? What changes in climate patterns, rainfall, growing season, storm inci-
             dence and severity, and sea level might ensue, and how much damage would these
             changes cause to humanity and to other species? These questions are difficult to
             answer, and legitimate scientific debates about the impact of anthropogenic GHG
             emissions continue.
                  Despite the scientific uncertainty, several facts are not in dispute. The temper-
             ature at the earth’s surface-the land, lower atmosphere, and surface layer of the
             ocean (the so-called mixed layer, the top 50 to 100 meters, where most sea life ex-
             ists)-is primarily determined by the balance of the incoming solar radiation and
             the outgoing reradiated energy. The earth is a warm mass surrounded by the cold
             of space and like all such masses emits so-called black body radiation whose fre-
             quency distribution and intensity depends on its surface temperature. The warmer
             the mass, the more energy it radiates. Incoming solar energy warms the earth. As it
             warms, more energy is radiated back into space. The temperature rises until the
             earth is just warm enough for the energy radiated back to space to balance the in-
             coming solar energy.
242   Part I1 Tools for Systems Thinking


           The amount of energy radiated back into space depends on the composition of
      the atmosphere. GHGs such as carbon dioxide and methane trap some of the en-
      ergy radiated by the earth, instead of allowing it to escape into space. Thus an in-
      crease in GHGs causes the earth to warm. The earth heats up until the energy
      escaping through the atmosphere to space rises enough to again balance the in-
      coming solar energy. Greenhouse gases reduce the emissivity of the atmosphere
      enough to warm the surface of the earth (including the oceans) to a life-sustaining
      average of about 15°C (59°F). Without GHGs in the atmosphere, the mean global
      temperature would be about - 17°C (1°F) and a blanket of ice would perpetually
      cover the earth.
           Natural processes have caused the concentration of carbon dioxide (CO,) in
      the atmosphere to fluctuate significantly over geological time, and surface temper-
      atures have fluctuated with it. Human activity has now reached a scale where it can
      affect these processes. As shown in Figure 7-7, the rate of anthropogenic GHG
      emissions has been growing exponentially since the beginning of the industrial
      age. Atmospheric concentrations of C 0 2 and other GHGs including nitrous oxide
      (N,O), methane (CH,), chlorofluorocarbons (CFCs), hydrofluorocarbons (HFCs),
      perfluorinated carbons (PFCs), and others have been growing exponentially, with
      concentrations of CO,, N,O, and CH, up by 30, 15, and 145%, respectively, since
      1800. Mean global surface temperature has been rising, though not in a steady pat-
      tern. Compared to the late 1800s, average global temperatures are about 0.5 to 1°C
      warmer today. By comparison, the mean global temperature during the last ice age,
      when sheets of ice 1000 feet thick covered much of the northern hemisphere, was
      about 5°C colder than today.
           Debate continues about the dynamics of the global climate system, its response
      to forcing by human activity, and the consequences of a rise in global mean tem-
      perature. The public discussion has been polarized by well-financed campaigns
      to discount the science. Nevertheless, consensus is emerging. In 1995, the UN
      sponsored Intergovernmental Panel on Climate Change (IPCC) concluded that
      global warming was indeed occurring, and that human activity was responsible,
      stating “The balance of evidence suggests a discernible human influence on cli-
      mate” (IPCC 1996). Through the UN Framework Convention on Climate Change
      (UNFCCC) various nations are negotiating limits to GHG emissions, though com-
      pliance remains elusive.
           Simulation models of various types are the primary research tool to explore
      these issues. The enormously detailed general circulation models (GCMs) calcu-
      late climate at finely spaced intervals covering the entire surface of the earth, but
      take GHG emissions as exogenous inputs. At the other extreme, so-called inte-
      grated climate-economy models close some of the feedbacks among the human
      economy, carbon emissions, and global climate but treat the carbon cycle and cli-
      mate as global aggregates with a small number of stocks. Tom Fiddaman (1997)
      analyzed many of the most widely used climate-economy models, identifying a
      number of problems and inconsistencies in them. For example, the widely cited
      DICE model (Nordhaus 1992a, 1992b) violates the law of conservation of mass by
      assuming that a significant fraction of carbon emissions simply disappear (Nord-
      haus assumed they flow into a sink outside the model boundary). Fiddaman (1997)
                  Chapter 7 Dynamics of Stocks and Flows                                                                                                      243


FlGiURE 7-7
GHG emissions,
concentration,
and global mean
temperatwre




                                                                                                                I       ,       .        ,       ,     .




                             -E     750-                                                        Mama Loa
                                                                                             Gas Recorder Data
                          O B
                          .-u .I!
                          5 $       700-
                          Za Es
                           gg
                          2s        650-
                                                  Siple Station
                                                 Ice Core Data

                                    600-,    -
                                                         I   ,    ,   ,   ,    ,     ,   '     '       '    /       '       '        I       '




                                    1.0'     "    "     I    '    "       "          '   ~         '            1       '       "                '

                                                                                                                                    Angell




                                      1800            1850                    1900                         1950                                      2 ( 00
                  Sources: Data from the Carbon Dioxide Information Analysis Center (CDIAC), Oak Ridge National
                  Laboratory (http://cdiac.esd.ornl.gov/trends/trends.htm). Emissions: Keeling (1997). Emissions in-
                  clude carbon from burning fossil fuels only and excludes other GHGs and changes in carbon flux
                  from, e.g., deforestation. COPin atmosphere: Siple Station ice core data (Neftel et al. 1994). Mauna
                  Loa gas recorder data (Keeling et al. 1997); concentration in ppmv converted to billion tons in total
                  atmosphere. Global mean surface temperature anomaly: Jones, Wigley, and Wright (1997) and Angell
                  (1997); rescaled so 1960-70 = 0.2'C.


                  developed a model that corrects these and other defects in common climate-
                  economy models and linked it to a model of the economy and energy system. The
                  model sectors were based on the relevant scientific knowledge of the global carbon
                  cycle and climate system and carefully calibrated to the available data.
244   Part I1 Tools for Systems Thinking


           Despite the differences among the models, all show the climate system to pos-
      sess enormous inertia. Changes in GHG emissions only slowly show up in changes
      in global temperature and climate, and the changes persist for many decades. To
      illustrate, Figure 7-8 shows an extreme conditions test using Fiddaman’s model. In
      the simulation, anthropogenic CO, emissions follow their historical path through
      the mid 1990s, remain constant until 2000, and then fall to zero after 2000. Sur-
      prisingly, though the rate of CO, emissions falls to zero in the year 2000, mean
      global temperature continues to rise for about three more decades. It then falls
      very slowly.
           The stock and flow structure responsible for the counterintuitive result that
      temperature rises even though emissions fall to zero is shown in Figure 7-9. The
      left side of the figure portrays the global carbon cycle; the right side portrays the
      global heat balance. Burning fossil fuels adds CO, to the atmosphere. There are
      several outflows from the stock of atmospheric CO,. Higher atmospheric CO, con-
      centration increases the rate at which CO, is consumed by aquatic life or dissolves
      into the mixed layer of the ocean. Eventually, CO, taken up by the surface layer
      diffuses to deeper waters, both through ocean currents and as detritus from aquatic
      life sinks. The transfer of carbon to the depths is slow, and mixing between the sur-
      face and abyssal waters is weak, so many carbon cycle models disaggregate the
      water column into a number of distinct states and model the transfer of carbon
      between adjacent layers explicitly. Fiddaman’s model utilizes 10 layers, enough to
      capture the slow adjustment of abyssal C 0 2 concentrations to changes in CO, in
      the mixed layer.
           Increased atmospheric CO, concentration also stimulates uptake of carbon by
      terrestrial plants (the flux of CO, to biomass). Carbon in biomass can be released
      back into the atmosphere through respiration and metabolic activity of animal and
      bacterial life and by fire (natural and human-caused). As biomass decays, the stock
      of carbon stored in soil increases (the flux of carbon from biomass to soil humus).
      The carbon in humus can be taken up directly into biomass as plants grow or can
      be released into the atmosphere through decay.
           Note that the model represents the inflow of CO, to the atmosphere from the
      burning of fossil fuels as flowing from an unlimited source when in fact the flow
      draws down the carbon sequestered in global stocks of fossil fuels. Similarly, the
      model does not capture the conversion of carbon in humus or the abyssal layer of
      the ocean into new stocks of fossil fuels. Although the dynamics of global warm-
      ing will play out over the next several centuries, this time horizon is so short rela-
      tive to the millions of years required to form oil, gas, and coal that these carbon
      flows can be safely ignored.
           The right side of Figure 7-9 shows the stock and flow structure for the heat
      balance of the earth’s surface, atmosphere, and oceans. The surface and atmos-
      phere, including the surface layer of the ocean, absorb incoming solar energy and
      radiate heat back into space. Heat is also transferred between the surface layer and
      the deep ocean, though at slow rates. The rate of heat transfer between surface and
      deep ocean depends on the temperature differential between the different layers,
      creating two negative feedbacks which seek to equilibrate the temperatures of the
      different layers. Similarly, net radiative forcing is the difference between the in-
      coming solar energy and the energy radiated from the warm earth back into space.
                        Chapter 7 Dynamics of Stocks and Flows                                       245


FIGURE
     7-8
Global tempera
ture rises well after
GHlG emissions
fall to zero.
Sini uIated emis-
sions fall to zero
in 2000. Mean
surface tempera-
ture contiinues tlo
 rise for roughly
 20 years




                                                                          t
                                      0.8   1                    Angel1
                                                                  Data




                                                                          DO     2025          205
                        Source: Fiddaman (1997).



                        The warmer the surface, the more energy is radiated back into space, cooling the
                        earth and forming another negative loop. The concentration of C 0 2 and other
                        GHGs increases net radiative forcing by reducing the rate at which energy is radi-
                        ated back into space for any given surface temperature.
                            The diagram (though not the full model) deliberately omits many additional
                        feedbacks affecting the rates of carbon flow and heat exchange as well as cou-
                        plings to other biogeochemical cycles. Knowledge of the nature and strength of
                        the many feedbacks coupling climate, carbon cycle, and human activity is still
                        evolving. Some of these feedbacks are negative and may offset GHG emissions or
246                      Part I1 Tools for Systems Thinking


FIGURE 7-9 Stock and flow diagram of global carbon cycle and heat balance
Burning fossil fuels adds C02 to the atmosphere, increasing net radiative forcing until the temperature
of the land, ocean surface, and atmosphere rises enough to balance reradiation of energy into space
with incoming insolation. The diagram deliberately omits many of the feedbacks, both positive and
negative, among the carbon stocks and global mean temperature. Flows with arrowheads at both ends
can be positive or negative (e.g., Net Radiative Forcing can be an inflow of heat to the atmosphere or
an outflow). The solid arrowhead indicates the positive direction of two-way flows.
                                                    Flux Biomass




      Flux Humus to




                                                                                       Insolation



  Flux Atmosphere
      to Ocean
                  b.3              ''     Flux Ocean
                                        to Atmosphere




                     I                   I                                                           Atmosphere
                           CO, in                                                                   & Upper Ocean
                                                                   Atmosphere
                         Mixed Layer                                                                 Temperature
                                                                  & Upper Ocean
                     n             Net C o p Fiux             ,                    ,
                                                                           Exchange ;Tempera7
                                                                                      +
                                                                                                              \

                                                                                                              f.
                                                                           between
                                  to Deep Ocean                           Surface and       Difference
                                                                          Deep Ocean


                           CO, in                                 Heat Stored in                          /
                                                                   Deep Ocean                        Deep Ocean
                         Deep Ocean
                                                                                                     Temperature
                                                                                               +
Source: Adapted from Fiddaman (1997).
Chapter 7 Dynamics of Stocks and Flows                                             247


warming. These include increased carbon uptake by biomass, stimulated by higher
C02 concentrations, and increased cloud cover from enhanced evaporation, re-
flecting more incoming sunlight to space. Particulate aerosols from fossil fuel con-
sumption (air pollution and smog) also increase reflection of incoming solar
radiation and may account for the slower than expected rate of temperature rise ob-
served in the Northern Hemisphere.
     Among the positive feedbacks driving climate change are changes in surface
albedo: Warming reduces the winter snow cover and shrinks the highly reflective
polar ice caps, thus increasing heat absorption and leading to further melting, less
snow cover, and still greater absorption. Scientists expect this positive loop will
cause much greater warming at the poles than in the tropics and more warming in
winter than summer. Thawing of permafrost may release large quantities of
methane from decay of organic matter, increasing the concentration of GHGs and
leading to further warming in another positive loop. Increased evaporation from
warmer land and surface waters may be self-reinforcing since water vapor is a
powerful GHG. At present it is not known whether the negative or positive feed-
backs dominate the dynamics nor how the dominance of the loops might change as
various nonlinearities come into play. However, Goulden et al. (1998) studied the
northern boreal forest of Canada and found that warming has resulted in net carbon
flux to the atmosphere as C 0 2released from decay of thawed biomass outweighed
increased carbon uptake by plants. For that biome, at least, the positive feedbacks
appear to dominate the negative loop of increased biotic activity.
     The impact of warming on sea level may also be driven by positive feedback.
The huge West Antarctic Ice Sheet (WAIS) consists of a floating tongue attached
to a larger ice mass so heavy it rests on bedrock below sea level. The WAIS holds
a lot of water: “If it melted away in a greenhouse-warmed world, it would raise all
the world’s oceans by 5 meters” (Kerr 1998, p. 17). If warmer seas cause the WAIS
to thin, it will rise farther off the sea bed, exposing more of the ice to melting and
accelerating thinning in a positive loop. As the edge thins, the higher ice on the
Antarctic land mass flows faster into the sea, where it is exposed to the warmer wa-
ters, further speeding melting in another positive feedback. Rignot (1998) notes
that a glacier with “[tlhis configuration is theoretically unstable because a retreat
of its grounding line (where the glacier starts to float) would be self-perpetuating
and irreversible” and shows that the grounding line of the Pine Island glacier feed-
ing the WAIS is retreating at 1.2 ? 0.3 kilometers per year. Ice cores show that
within the past 1.3 million years, “at a time perhaps not much warmer than today,
the WAIS wasted away to a scrap and flooded the world’s coasts” (Kerr 1998,
p. 17). Ice core data from Greenland also suggest the paleoclimate repeatedly
warmed and cooled, with corresponding changes in snowfall, over time scales of
only decades. These rapid changes suggest positive feedbacks may have domi-
nated climate dynamics in geologically recent times.
     It will take years of research to discover all the feedbacks that drive the climate
and determine the likely effects of greenhouse warming. Nevertheless, the stock
and flow structure of the global carbon cycle and heat budget explains some basic
features of the dynamics. The stock and flow structure shows how it is possible for
248   Part I1 Tools for Systems Thinking


      the global temperature to rise even after human GHG emissions fall to zero. When
      emissions fall to zero the inflows to the stock of atmospheric carbon fall below the
      outflows. Therefore the stock of CO, in the atmosphere peaks and begins to fall.
      The concentration of CO, in the atmosphere falls only slowly, however. First, the
      uptake of carbon by biomass falls as the concentration of CO, in the atmosphere
      declines, while CO, continues to flow into the air from burning and decay of bio-
      mass and humus stocks. Second, as atmospheric C 0 2 falls, the flux of carbon from
      the air to the mixed layer of the ocean falls, while the flux of carbon from the ocean
      to the air increases. These compensatory responses slow the decline of atmospheric
      CO, so that 50 years after human emissions stop completely, the concentration of
      CO, in the model atmosphere has fallen back only to its 1990 level.
           The heat content of the surface layer rises as long as incoming radiation ex-
      ceeds the heat radiated back to space or transferred to the deep ocean. Though
      falling after the year 2000, global atmospheric C 0 2 concentrations remain high
      enough to reduce the energy radiated back to space below incoming insolation.
      Declining atmospheric C 0 2 after 2000 means global mean temperature grows at a
      diminishing rate. By about 2030 the surface has warmed enough and the concen-
      tration of CO, in the atmosphere has fallen enough for insolation to be balanced
      again by the earth’s black-body radiation and the rate of heat transfer to the deep
      ocean. Note that global mean temperature falls only slowly after 2030. First, the
      slow decline of GHG concentrations after 2000 slows the increase in radiative
      emissivity. Second, during the warmest decades when the surface temperature ex-
      ceeded the temperature of the deep ocean, heat flowed from the surface layer to the
      deep. As the surface layer cools, heat stored in the deep ocean now flows back to
      the surface, slowing atmospheric cooling.
           The stock and flow structure of the carbon cycle and heat balance explains the
      seemingly paradoxical result that temperatures can rise even when emissions fall.
      There are several lessons. First, global warming cannot be proven or disproven by
      correlating emissions and temperature: the dynamics are too complex for such
      naive commonsense approaches. Second, the full impact of past emissions has not
      yet been observed. The oceans and terrestrial carbon stocks have been absorbing
      carbon out of the atmosphere at higher rates, suppressing the rise in atmospheric
      CO, concentrations. And as these stocks increase, their absorption capacity dimin-
      ishes. The impact of future emissions on atmospheric CO, may well be larger than
      that observed in the past. Third, the inertia of the system means further warming
      and climate change are already underway. Action to halt warming must be taken
      decades before we can know what the consequences of warming will be and before
      scientific certainty about the dynamics of the global climate can be gained.
           Most important, the stock and flow structure of the global climate means sta-
      bilizing emissions near current rates will not stabilize the climate. Figure 7- 10
      shows a simulation in which emissions are stabilized in 1995. The concentration of
      atmospheric CO, continues to rise, more than doubling by 2300. Global mean sur-
      face temperature rises by about 3°C. Many industrialized nations agreed at the Rio
      conference on the environment to stabilize their GHG emissions at 1990 levels,
      and 38 industrialized nations agreed at the 1997 Kyoto conference of the UNFCCC
      to reduce emissions by 2012 to about 95% of 1990 rates. But the US Senate de-
      clared the treaty dead on arrival. Implementation remains elusive; signing a treaty
                                       :v
                      Chapter 7 Dynamics of Stocks and Flows                                                                    249



FIGURE 7-10
Stabilizing GHG
emissions does
not stabilize the
climate.
                                                  L
Stabilizing GHG
emiissions at 19!35
levels causes at-                      2
mospheric COP
concentrations to
double by 2300,
                                         History Simulati
                                       1950
                                       0       2000
                                                 I . , 2050
                                                        .    ~..~'~''''l.'.'~'"'~'
                                                                         2100            2150    2200            2250    2300
while mean global
surface tc,lmpera-
                                  1
ture increases
about 3°C;. Even
                                      8ool ' ' I '
                                           History Simulation
                                           "         "   "   I   '   '   "   I   '   "   "   "   "   I   '   "   '   I   A
under the pro-
posed Kyoto
agreement, global
emissions are
 likely to increase
substantially over
the next several
 decades.




                                       1950     2000     2050            2100            2150    220C
                      Source: Fiddaman (1997)

                      is one thing, actually reducing emissions another. Most troubling, the emissions of
                      rapidly developing nations such as China continue to grow at high exponential
                      rates. The US Energy Information Administration forecast in 1997 that GHG emis-
                      sions from developing nations would nearly double by 2015, accounting for the
                      large majority of the world total (Malakoff 1997).
                           While different climate models differ in their details and in their estimates of
                      future warming, all agree that stabilizing emissions near current levels will not sta-
                      bilize the climate. Mitigating the risk of climate change from global warming re-
                      quires a substantial decline in the rate of GHG emissions. The world has yet to face
                      up to the inexorable logic of the stocks and flows of the global climate system.
250          Part II Tools for Systems Thinking



7.3   SYSTEM DYNAMICS IN ACTION: THE WAR ON DRUGS
            In the 1980s the use of cocaine increased dramatically. As cocaine spread, crime,
            violence, and health problems grew exponentially. The United States declared a
            war on drugs. A new federal agency, the White House Office of National Drug
            Control Policy (ONDCP), headed by the “drug czar,” was appointed to oversee the
            campaign. Penalties for possession, sale and use of drugs were stiffened. Billions
            were spent to increase enforcement, especially to reduce the flow of cocaine into
            the US, estimated by the ONDCP to be 550 to 660 metric tons in 1989. The focus
            of the war on drugs was primarily the supply side: slashing the production of co-
            caine, choking off smuggling into the US, and stiffening penalties for possession
            and sale. On the demand side, kids were told to “Just say NO.”
                 Did it work? In the late 1980s the data told a conflicting story. Some drug data
            showed improvement. Through the “National Household Survey” (NHS) and
            “High School Senior Survey” (HSSS), the government regularly asks people about
            their use of alcohol and drugs. To assess trends in incidence and prevalence, the
            surveys ask whether people have ever used cocaine, whether they’ve used it in the
            last year, and whether they’ve used it in the last month. Figure 7-11 shows NHS
            data for the fraction of people responding that they have used cocaine in the past
            month. According to the surveys, cocaine use was falling sharply, with less than
            1% of the population reporting past month cocaine use in 1990, down from 3% in
            1985. The drop in reported use coincided with a sharp increase in the seizure rate,
            to more than 75 metric tons per year (Figure 7-11). The war on drugs seemed to be
            working; citing these data, the administration called for even more money to finish
            the job.
                 However, other indicators showed the problem was getting worse. Arrests for
            possession and sale of cocaine, the number of emergency room visits associated
            with cocaine, and the number of cocaine-related deaths all showed exponential in-
            creases, while the purity of cocaine on the street was growing and the street price
            was falling (Figure 7-11). By these measures, cocaine use was up sharply and
            availability was growing. Critics, citing the failure of prohibition in the 1920s and
            1930s, argued that interdiction could never work and called for stronger demand-
            side measures (MacCoun and Reuter 1997 review the debate). Others argued that
            decriminalization would eliminate the crime problem caused by use of illegal
            drugs and allow the government to regulate purity to prevent accidental overdoses.
                 Much of the debate focused on which data series were right and which were
            wrong. The stakes were high: Besides the issues of public health and safety, the
            drug war was prosecuted and data series were collected by an alphabet soup of
            federal and state agencies, including the FBI, DEA, SAMHSA, NIJ, NIDA, DEPB,
            ONDCP, and CIA.2 Each argued for the primacy and correctness of its data and




                 2Federal Bureau of Investigation, Drug Enforcement Agency, Substance Abuse and Mental
             Health Services Administration of the Department of Health and Human Services, National
             Institute of Justice, National Institute on Drug Abuse, Drug Enforcement Policy Board, Office of
             National Drug Control Policy, and Central Intelligence Agency.
                                                                    0
                                                                    m
t'     , " L " " " " ' '
                                                                    m
                                                                    c


                                                                                                                                                                   e0
                                                                    m                                                                                              m
                                                                    m                                                                                              m
                                                                    m                                                                                              r
                                                                    c


                                                                                                                                                                   W
                                                                    W                                                                                              m
                                                                    CO                                                                                             m
                                                                    m                                                                                              c
                                                                    c



                                                                    d                                                                                              .;r
                                                                    m                                                                                              m
                                                                    m                                                                                              m
                                                                                                                                                                   c
                                                                    c


                                                                    N                                                                                              N
                                                                    m                                                                                              m
                                                                    m                                                                                              m
                                                                                                                                                                   7
                                                                    c



                                                                    0                                                                                              0
                                                                    m                                                                                              m
                                                                I
                                                                    m                                                                                              m
                                                                                                                                                                   7
                                                                    r


                                                                    0)
                                                                                                                                                                   m
                                                                    b                                                                                              b
                                                                    m                                                                                              m
                                                                                                                                                                   7
                                                                    c



                                                                    W                               W                                                              W
                                                                                                                                                                   b
-I------,         '   '   '    I   '   '   '    I   '   '   '
                                                                    b
                                                                    m        , " ' , , ' ' # . - b
                                                                                                 m            ,   "   '   1   "   '   1   "   '   1   "   '
                                                                                                                                                                   m
a           nn                0                In                           0         0         0    -   0    0               0                   0            0   c
                                                                    r-
0           ilc               In               N
r.




                                                                    0                               0
                                                                    m                               m
                                                                    m                               m
                                                                    c                               c



                                                                    m                               m
                                                                    m                               m
                                                                    m                               m    -
                                                                    7                               7




                                                                    W                               (D
                                                                    m                               m
                                                                    m                               m    -
                                                                    c                               c



                                                                    P                               P
                                                                    m                               m
                                                                    m                               m    -
                                                                    c                               c



                                                                    N                               N
                                                                    e0                              m
                                                                    m                               m    -
                                                                    r                               c



                                                                    0                               0
                                                                    m                               m
                                                                    m                               m    -
                                                                    r                               c



                                                                    co                              m
                                                                    b                               b
                                                                    m                               m    -
                                                                    r                               c



                                                                    W
                                                                    b
                                                                     m                              m
                                                                     c       0        0         < e      o        0                       0                   0
                                                                             0        0                  0        0                       0                   0
                                                                             -=J      N                  0)       W                       d                   01

                                                                         ieaK/aldoad puesnoyl


                                                                                                                                                                    251
252   Part I1 Tools for Systems Thinking


      drug-enforcement programs as they struggled to gain a larger share of more than
      $10 billion per year devoted to the war on drugs.
           Supporters of the interdiction strategy argued that the survey data directly
      measured what counts-the use of drugs-while other indicators were indirect.
      They argued that rising arrest rates and seizures reflected greater enforcement, not
      greater drug use, and were therefore a sign of success; falling prices, rising purity,
      and the surge in medical emergencies and deaths simply reflected the substitution
      of more potent crack for the less pure powder form. Critics of interdiction and the
      survey data argued that drug users are less likely than law-abiding citizens to be se-
      lected for or participate in the surveys. Many cocaine users are likely to deny they
      use drugs when the government asks. Defenders of the surveys pointed to the so-
      phisticated sampling methods they used to account for possible underrepresenta-
      tion of certain subpopulations. They guaranteed anonymity to survey respondents
      and claimed that while “[tlhe value of self-reports obviously depends on the hon-
      esty and memory of sampled respondents[, rlesearch has supported the validity of
      self-report data in similar contexts” (SAMHSA 1994).
           In the late 1980s the National Institute of Justice commissioned a study to re-
      solve the apparent paradox of declining measures of cocaine use and rising con-
      sumption, crime, arrests, and deaths. As part of the study, a system dynamics
      model was developed to integrate the demand and supply sides of the market
      (Homer 1993, 1997). The full model consisted of several hundred equations and
      included a detailed representation of the stock and flow structure of users, along
      with the feedbacks among different market actors, the market, and the criminal jus-
      tice system.
           Figure 7-12 shows a simplified representation of the stock and flow structure
      for the different categories of drug users represented in the model. The NHS con-
      siders all persons age 12 and over to be potential drug users. As people in this age
      group first experiment with cocaine they move from the “never used” population
      to the stock of active casual users (those who have used cocaine in the past month
      but are not addicted). Some casual users find they cannot control their cocaine con-
      sumption and become compulsive users. Active users, both casual and compulsive,
      can stop, becoming “transitional users” (those who have used cocaine in the past
      year, but not in the past month). Transitional users can relapse, becoming active
      users again. After a year without any cocaine use, transitional users are reclassified
      as ex-users. Some ex-users relapse, becoming active users again. Others quit per-
      manently. There are, of course, death rates out of each stock, both from drug-
      related causes and all other sources.
           The full model has a more complex stock and flow structure than shown
      in Figure 7- 12, explicitly distinguishing between casual and compulsive transi-
      tional and ex-users and between users of powder and crack cocaine. The model
      accounted for escalation from casual to compulsive use and for switching between
      powder and crack. This disaggregation was necessary because the probabilities
      of moving from one state to another depend on the form and intensity of use.
      Compulsive users are less likely to quit and more likely to relapse, and crack users
      are more likely to escalate from casual to compulsive use and suffer higher re-
      lapse rates.
                   Chapter 7 Dynamics of Stocks and Flows                                           253



FIG~JRE 7-12
Cocaine use:
stocks and flows




                    r    Rate
                                  Active
                                  Casual
                                  Users
                                              -
                                                       T7

                                                  Escalsion to
                                                  Compulsive
                                                     Use

                                            Total Active Users

                                                   Transitional
                                                   User Relapse
                                                               Active
                                                           bCompulsive
                                                               Users




                                                                        Relapse
                                                                                       +ew3
                                                                                        Death Rate
                                                                                       (All Causes)
                                                       z4
                                                            -             I
                                                                         Rate

                                  I
                                  Transitionall
                                     Users
                                                    Quit
                                                               Ex-Users


                                                    Rate
                                          Ever-Used Population
                   Source:Adapted from Homer (1993).


                        Note that the categories of use in the model can be directly compared to those
                   used in the surveys. The total number of active users, both casual and compulsive,
                   for both powder and crack, is the number of people who have actually used cocaine
                   in the past month. The sum of the active users and the transitional users is the total
                   number who actually used cocaine in the past year. Finally, the sum of active, tran-
                   sitional, and ex-users is the total number who have ever used cocaine.
                        What are the determinants of the initiation rate-what causes people to use co-
                   caine for the first time? Studies show most people begin using drugs through peer
                   influence-by observing others using drugs and through their membership in so-
                   cial networks in which others use drugs (that is, by hanging with the wrong
                   crowd). As more people start using cocaine, the social networks of users expand,
                   bringing still more nonusers into contact with the drug, in a positive feedback
                   process analogous to the spread of an infectious disease (chapter 9). The strength
                   of the social exposure feedback depends on the social aura of the drug: how chic
                   cocaine is perceived to be (is this the drug the opinion leaders, the beautiful peo-
                   ple, are using this year?). The positive feedback also depends on whether current
254   Part I1 Tools for Systems Thinking


      and potential users view the drug as benign-is it perceived to offer a good high
      without negative effects such as addiction, bad trips or the risk of sudden death?
      Price has a comparatively modest effect, at least in higher socioeconomic groups,
      because high price and scarcity confer social status on those who can provide the
      drug for friends at parties or in the workplace. In the mid 1970s, as the cocaine
      epidemic began, cocaine was viewed as a benign, nonaddictive drug posing little
      health risk. It became the in-group drug of choice among certain professional
      elites. The entertainment industry reinforced the chic image of the drug. All these
      self-reinforcing processes are captured by the Word of Mouth loop R1 in Fig-
      ure 7-13.
           The dynamics of the market reinforced the growth of the epidemic. As con-
      sumption increased, the supply side of the market became much more efficient.
      Price declined and purity increased. The growing scale of the industry created huge
      incentives for technological and organizational innovation by producers and smug-
      glers. The introduction of crack cocaine in 1981 was the most important, but far
      from the only, technical innovation in the market. As in many legitimate industries,
      growth led to production and especially distribution scale economies. Horizontal
      and vertical market integration through the cocaine cartels cut costs and led to
      more consistent product quality. Growing experience led to a substantial learning
      curve as harvesting, production, smuggling, distribution, and money laundering
      operations were improved. These scale and learning effects created additional pos-
      itive feedbacks leading to wider availability, greater purity, and lower prices, mak-
      ing cocaine affordable and accessible to all (loop R2).
           As long as people perceived the health and legal risks of cocaine to be small,
      these positive feedbacks dominated the system. Cocaine use mushroomed, spread-
      ing gradually from middle and upper income, trend-conscious populations on the
      east and west coasts to every social and income level in every state of the country.
           Why then did the data show such a large drop in the incidence of current co-
      caine use after 1985? Supporters of the interdiction strategy credited the adminis-
      tration’s supply-side policy. They argued that enhanced enforcement increased the
      fraction of cocaine seized, cutting the availability of the drug (the balancing Sup-
      ply Disruption loop B 1) and that aggressively arresting and incarcerating pushers
      and users helps clean up the Streets (the balancing loop B2). Both these negative
      loops, it was argued, cut drug use, as indicated by the survey data.
           However, stock and flow structure for drug users showed that the survey data
      could not be correct and were substantially understating the prevalence of drug
      use. In addition to asking about past month use, the NHS asks respondents if they
      have used cocaine in the past year and if they have ever used cocaine. Homer care-
      fully disaggregated the user population into stocks corresponding to these cate-
      gories so the model could be directly compared to the data.
           Figure 7-14 shows the NHS data for the fraction of the population who re-
      sponded affirmatively when asked if they had ever used cocaine. Note that the
      reported ever-used-cocaine population peaks in 1982 at about 12% and falls to
      about 10% by 1988.
           The lifetime cocaine prevalence data in Figure 7-14 is the ratio of the ever-
      used population to the total population (those who never used plus those who ever
      used). The inflow to the total stock of people who have actually used cocaine is the
     FIGURE 7-13 Feedback structure of the cocaine epidemic

                                  Underreporting of
                                     Cocaine Use
                                                     /



                               (Fraction of Users Lying)
                                                           - Social
                                                           Exposure to
                                                                                       Repcrtd
                                                                                     Prevalence of
                                                                                     Cocaine Use




                                                             Word of Mouth

                Social
             Acceptability                                          /Cocaine User Populatioa                   Cocaine Market
               of Drugs                                              Disaggregated by
                                                                     Preferred form
                                                                                                  @
                                                                                                 Scale and
                                                                                                                Retail price
                                                                                                                Purity
                                                                                                                Retail sales
                                                                     Intensity of use                           Imports
                                                                -    Recency of use
                                                                                                 Learning
                                                                                                  Effects




                                                                                             +
                                                                                            Cocaine-
                                           Health
                                           Risks                                             Crime



                            Perceived
                           Legal Risks                                                           Enforcement Intensity;


                                                                     Incarceration
                                                                                     +
     Source:Adapted from Homer (1993).
h)
tn
cn
256                   Part I1 Tools for Systems Thinking



FIGURE 7-14
Survey estimates                .-c0
                                -
                                Q                    NHS Lifetime User Prevalence Fraction
of lifetime cocaine             f


prevalence




                                -m
                                ?
                                0
                                p'o.00       ,   ,   ,   ,   ,   ,   ,   ,   ,   ,   ,   ,   I   ,   ,   ,   ,   ,   ,




                      initiation rate. The only outflow is death. The only way the stock of people who
                      have ever used cocaine can decline is for the death rate of current and past users to
                      exceed the initiation rate of new users.3 Yet the survey data reported a 3.2% drop
                      in the number of people who have ever used cocaine from 1982 to 1988. Even if
                      the rate at which people tried cocaine for the first time fell to zero in 1985-even
                      if every man, woman, and child in the US who had never used cocaine just said
                      NO !, something not even the administration believed-mortality rates of the ever-
                      used population are too small to cause the reported decline in the number of peo-
                      ple who have ever tried cocaine. Even with the most optimistic estimates for the
                      decline in the initiation rate, it is physically impossible for the stock of people who
                      have ever used cocaine to fall as quickly as the surveys ~uggested.~
                           Why then did the reported incidence of use fall so dramatically after 1985?
                      There are two main reasons. First, the surveys presume that their samples are prop-
                      erly stratified, that is, that the representation and response rates of subpopulations
                      (such as different geographic, ethnic, racial, and socioeconomic groups) are ad-
                      justed to match the proportion of these groups in the overall population and that
                      any underrepresentation is constant through time. Heavy drug users, however, are
                      much less likely to be interviewed for the survey. Though the NHS methodology
                      attempted to adjust for this underrepresentation, they cautioned that
                         Prevalence estimates for specific subgroups are sometimes based on modest to
                         small sample sizes, which may lead to substantial sampling error. . . [Tlhis report
                         does not present estimates for some segments of the US population that may con-
                         tain a substantial proportion of drug users, such as transients not residing in shelters


                          31n principle, the lifetime prevalence fraction could fall if those in the ever-used population emi-
                      grated from the US to other countries at a rate much higher than that of those who have never used
                      cocaine. These rates, however, are negligible. For the survey to be correct the required outmigration
                      of drug users would greatly exceed all outmigration from the US.
                          4The problem in the survey data is worse. The NHS reported a drop in thefraction of the popu-
                      lation that has ever used cocaine. The decline in relative lifetime prevalence would require the
                      death rate of former cocaine users to greatly exceed the death rate of those who have never used
                      cocaine. The difference in death rates, however, is very small, partly due to the low excess mortal-
                      ity of active users and largely because most members of the ever-used population no longer use
                      cocaine and experience mortality rates about the same as the never-used population.
Chapter 7 Dynamics of Stocks and Flows                                                 257


   (e.g., users of soup kitchens or residents of street encampments) and those incarcer-
   ated in county jails or State and Federal prisons (SAMHSA 1994).

That is, few federal workers are willing to knock on the doors of a crack house to
ask the occupants whether they use illegal drugs. Consequently, active and espe-
cially compulsive users are underrepresented in the surveys. Because these popu-
lations grew rapidly in the 1980s, the surveys systematically underestimated the
growth in cocaine use.
     Second, and more importantly, increasing legal risks caused a larger fraction
of current and especially former users to deny they ever used cocaine. In plain lan-
guage, more people lied about their past cocaine use. The changing distribution of
cocaine users and declining social acceptance of cocaine led to systematic under-
estimation of cocaine prevalence in the survey data.
     By integrating all the available data into a consistent and unified framework,
the model provided more accurate estimates of drug use than were available previ-
ously. Model estimates of the ever-used population (along with the other categories
of drug use) were derived to be consistent with other demographic, crime, health,
price, and purity data, constrained by the stock and flow structure of the population
and epidemiological and medical data on health risks. Understanding the dynam-
ics of the stocks and flows of users helps reconcile the apparently contradictory
data. Figure 7-15 compares the model’s behavior for reported lifetime use against
the survey data, along with the model’s estimate of the actual ever-used population.
The actual population of past users must have continued to grow because the num-
ber of people trying cocaine for the first time exceeded the death rate of those who
had ever tried it. The availability, purity, and use of cocaine were in fact increasing
throughout the late 1980s despite the billions spent on enforcement and supply
reduction.
     In hindsight it seems quite obvious that the stock of people who have ever used
cocaine cannot decline as rapidly as the data suggested, so the survey data should
immediately have been challenged. But hindsight is always crystal clear. The fact
remains that the data were not challenged. Instead, the government used the survey
data to take credit for winning the drug war, to justify intervention in the affairs of
other nations, and to lobby for tougher penalties, greater powers for law enforce-
ment agencies, more prisons, and more resources to defend the borders of the US
against the threat of foreign drugs.
     Perhaps the administration knew the data overstated the reduction in drug use
and used it cynically to manipulate public opinion and the congress. Even if true,
it immediately begs the question of why others in government, along with the me-
dia, policy analysts, and the public at large did not recognize the flaw in the data.
     The administration, congress, and the media all focused on the data showing
recent use-the NHS past month or past week data, along with the HSSS-rather
than lifetime use. Recent use provides a better snapshot of current drug trends, and
showed the largest decline, making the case most favorable to the administration.
However, the data showing decline in recent use confounded the actual decline
in use with the increase in underreporting. The two sources of decline cannot be
disentangled from the recent-use data because the recent user stock can drop as
people quit; likewise, past users age out of the high school senior population. It is
258                    Part I1 Tools for Systems Thinking


FIGURE 7-15
 Simulated vs.
actual population
of lifetime cocaine                   0.2-
 users                          S

 Note that while the           .-c0
survey data show               =E
a drop in the ever-
used population
after 1982, the                                                     Fraction
model estimates                        o , , , . , , , , , , , , , , , ,                     I   ,


for the actual                         1976        1980      1984              1988   1992           1996

population of                  Source: Homer (1993, 1997).
those who have
ever used cocaine
continue to rise,
                       only by explicitly accounting for the stock and flow structure of drug use-for the
though at a
                       inexorable accumulation of users into the ever-used population-that the two com-
diminishing rate.
Increasing legal       peting sources of decline in current use data can be separated. Unfortunately, the
risks led to a large   ability to understand basic stock and flow relationships is far too rare in our soci-
increase in the        ety today, even among many professional policy analysts.
fraction of former
users who denied       7.3.1          The Cocaine Epidemic after 1990
their cocaine use.
                       The model showed persuasively that the survey data significantly underestimated
                       cocaine use and highlighted the failure of the supply-side strategy. As MacCoun
                       and Reuter (1997, p. 47) put it, “The probability of a cocaine or heroin seller being
                       incarcerated has risen sharply since about 1985 but that has led neither to increased
                       price nor reduced availability.” However, a close look at the simulation in Figure
                       7-15 shows that by the late 1980s the number of people who had ever used
                       cocaine, though still rising, was growing at a diminishing rate. Therefore the ini-
                       tiation rate must have been falling. By the mid 1990s, the epidemic began to abate:
                       the growth of cocaine-related medical emergencies and deaths slowed; arrests fell
                       slightly. The ONDCP estimated net imports in 1995 at between 421 and 5 13 metric
                       tons, with 98 metric tons seized, leaving net cocaine available on the streets of
                       America at about three-quarters the 1989 level. The model, originally developed
                       in the late 1980s, forecast these dramatic shifts in cocaine use quite well (Fig-
                       ure 7-16).
                            Note that the point-by-point fit of the model in the 1990s isn’t perfect, and you
                       should not expect it to be. Simulated arrests are too high, and the model does not
                       track the temporary dip in cocaine related medical emergencies in 1990-91. Never-
                       theless, the model’s ability to capture the turning point in the epidemic, from
                       exponential growth to gradual decline, is quite remarkable, considering that the
                       simulations shown in Figure 7-16 were based on data available only through 1989.
                       The only exogenous inputs affecting model behavior after 1990 are the target
                       population (those age 12 and over) and the prevalence of marijuana use (a proxy
                       for social tolerance of drugs). Changes in data-reporting systems and definitions
                       were not included.
                      Chapter I        Dynamics of Stocks and Flows                                                      259



FIGIJRE
      7-16                                                                                  History Forecast
Simulated vs.




                                                                                                                  1
                                               1
                                  L
actual cocaine                          600-
epidemic                          P
                                  -
                                  a,
                                  P
Dashed lines,
data; solicl lines,               % 4001
                                  -0
model.                            m
                                  u)
                                  s 200:
                                  c
                                  I-


                                           0                                                                      1996
                                           1976          1980               1984             1988         1992



                                                                                            History Forecast




                                  - 0.05             ~   "     "    '   ~   "   "   "   '    '   *
                                  5            .   Simulated                                History Forecast




                                           1976              1980           1984             1988          1992   1996
                                  Source: Homer (1993, 1997).



                          Adding additional exogenous inputs could improve the fit to the data. But
                      models should not be tuned to fit data by introducing exogenous variables whose
                      sole function is to improve the correspondence of model output to data. Exogenous
                      variables must be justified by significant real world evidence independent of their
                      potential contribution to historical fit. Further, variables involved in any feedback
                      loops judged to be potentially significant relative to the model purpose must be
                      captured as part of the model's endogenous structure and cannot be used as exoge-
                      nous inputs to improve historical fit.
260   Part I1 Tools for Systems Thinking


           While the model shows that the survey data overestimated the decline in co-
      caine use, model-generated estimates of the actual number of active users, while
      remaining significantly higher than the estimates reported in the surveys, do show
      a decline. The field research and model results showed the drop in cocaine use was
      not caused primarily by the Supply Disruption Loop B 1 in Figure 7-13 or by the
      Clean up the Streets loop B2, as supporters of the interdiction policy claimed.
      Rather, the exponential growth of cocaine use was eventually halted by two nega-
      tive feedbacks involving public perceptions of cocaine’s health and legal risks.
      First, cocaine is not the benign substance it was thought to be in the 1970s. As peo-
      ple began to experience or hear about the Negative Health and Social Effects of the
      drug, they became less likely to start and more likely to stop (balancing loop B3 in
      Figure 7-13). Second, growing legal risks of drug use due to higher arrest rates and
      longer sentences decreased the willingness of people to start and increased the quit
      rate-the Fear of Arrest reduced usage (balancing loop B4). As the population of
      active users began to fall, the social exposure of nonusers also fell, weakening the
      reinforcing Word of Mouth loop (R1).
           Unfortunately, both of these negative loops involve long delays. First, there is
      a lag between growth in cocaine use and the incidence of harmful health and legal
      effects. As the initiation rate grew exponentially, so did the stock of active casual
      users. The stock of compulsive users also rose exponentially, though with a sub-
      stantial lag. The lag in the growth of the compulsive user population is important
      because compulsive users are more likely to experience severe health effects (es-
      pecially as they turn to crack) and more likely to commit drug-related crimes in-
      cluding pushing the drug to finance their own habits. Thus the exponential growth
      in cocaine-related crime, arrests, medical emergencies, and deaths lags behind the
      growth of the casual user population, which in turn lags behind the initiation rate.
           There is a further lag in the perception by the public of the true health effects
      of cocaine. Most people don’t read the New England Journal of Medicine or the
      Annals of Addiction to learn about the health risks of illegal drugs. Instead, public
      perceptions of risk are strongly conditioned by personal experience, personal
      acquaintance with someone harmed by cocaine, and media reports of high-profile
      individuals who were arrested for, injured by, or died from cocaine use, such as the
      comedian Richard Pryor, who was severely burned while freebasing, or the Uni-
      versity of Maryland basketball star Len Bias, who died of acute heart failure while
      doing cocaine to celebrate his selection as a top draft pick by the Boston Celtics of
      the National Basketball Association.
           The strength of all these channels of public awareness therefore lags behind
      the population of active users driving the growth of the epidemic. Exponential
      growth in cocaine use did eventually reduce the social acceptability of the drug and
      thus the initiation rate. However, the stock of active users lags well behind the ini-
      tiation rate. The stock of active users will rise as long as initiation exceeds the rate
      at which people stop using, and the stock of compulsive users increases as long as
      the escalation rate exceeds the rate at which compulsive users stop. The dynamics
      of the stock and flow structure inevitably mean that the population of drug users,
      especially the compulsive users responsible for most of the crime and health ef-
      fects, continues to grow even after the initiation rate peaks and falls. The delay en-
      sures that the reinforcing social exposure and word of mouth feedbacks dominate
Chapter 7 Dynamics of Stocks and Flows                                           261


the negative risk perception loops in the early years of the epidemic, leading to a
later and higher peak for incidence and prevalence.
     Still, by the late 1980s, nearly every community had experienced the arrest, in-
jury, or death of at least one of its promising young people, slowly strengthening
the negative feedbacks that slow the initiation rate. Ironically, the cocaine epidemic
did not abate because interdiction made the drug less available; on the contrary, the
data showed growing accessibility, purity, and affordability throughout the 1980s.
Instead, the very abundance of cocaine, by leading to a large increase in personal
knowledge of its harmful effects, led people to turn away from the drug. No longer
chic, stripped of its social aura and benign image, those who craved escape from
the world turned from cocaine to other drugs. Thus, the cocaine epidemic was ul-
 timately self-limiting.
      The feedback structure outlined in Figure 7-13 is quite general and applies to
 any harmful drug, legal or illegal. The positive feedbacks generating growth in us-
 age act swiftly, while the negative feedbacks that deter usage, particularly public
 recognition of a drug’s harmful effects, are only perceived slowly. The result is the
 characteristic boom and bust pattern for drug use. Each new or newly popular drug
 generates a wave of naive enthusiasm in which users extol its benefits, only to dis-
 cover as the population of users grows and more people escalate to compulsive use
 that the drug isn’t as benign as people were led to believe.
      In fact, the cocaine epidemic of the 1980s was not the first. A similar boom and
 bust in cocaine use occurred in the late 1800s. It began with medicinal use, as co-
 caine was praised by the medical community, including Freud in his famous 1884
 paper “On Coca,” as a cure for opium addiction, alcoholism, fatigue, depression,
 nervousness, timidity, impotence, and seasickness, among other complaints. Fol-
 lowing the classic pattern, cocaine moved into more general and recreational use,
 becoming an ingredient in Coca-Cola and some cigarettes. As use spread, avail-
 ability and purity increased; instead of injecting or drinking the preparation, pow-
 der for snorting became popular. Soon the harmful effects began to be experienced,
 observed, and reported in the medical and popular press. By the early 1900s, co-
 caine use had spread from social elites to lower social classes. Communities across
 the country struggled to deal with compulsive users (known as “coke fiends”), and
 “by 1914 the Atlanta police chief was blaming 70 percent of the crimes [in the city]
 on cocaine” (Grinspoon and Bakalar 1985, p. 38). In response, legal restrictions
 and prohibitions grew increasingly severe; in 1922 congress defined cocaine as a
 narcotic and banned importation of coca; by 1931 every state had restricted its sale
 and most made possession a crime. Cocaine use fell from its peak and remained
 low as people turned to other drugs, until the current epidemic began. Similar
 waves of drug use have been repeatedly observed for the opiates, for psychedelics,
 and for various stimulants and barbiturates.
      While epidemics of any particular illegal drug are ultimately self-limiting (if
 the drug is harmful enough) people have always sought out mind-altering sub-
 stances. Even as one drug falls out of favor, new epidemics begin, centered on new
 drugs for which there is as yet no experience of harmful effects or on old drugs for
 which the hard-won knowledge of harm gained by prior generations has faded
 from collective memory. The modest decline in cocaine use in the 1990s led to an
 increase in the use of other drugs, including marijuana, methamphetamine, and
262       Part I1 Tools for Systems Thinking


          most troubling, a resurgence of heroin use, more than 20 years after the last wave
          of heroin crested. This latest heroin epidemic was stimulated by the usual self-
          reinforcing word of mouth and media feedbacks, including the glorification of
          “heroin chic” in popular culture and Calvin Klein underwear ads.5

7.4 SUMMARY
          This chapter showed how stocks and flows generate dynamics. The process of ac-
          cumulation is equivalent to integration in calculus. The amount added to a stock in
          any period is equal to the area swept out by the net rate of change in the stock over
          that period. Conversely, the slope of the trajectory of a stock at any time is its de-
          rivative, the net rate of change. Graphical methods for integration and differentia-
          tion were introduced. Given the behavior over time for the rates affecting any
          stock, you can deduce the behavior of the stock; given the trajectory of the stock
          you can deduce its net rate of change, all without use of calculus. The ability to re-
          late stocks and flows intuitively is essential for all modelers, even those with ex-
          tensive mathematics training, because most realistic models have no analytical
          solutions. Examples show that understanding the dynamics of stocks and flows,
          even without feedback, can yield insight into important problems.




             5Further reading: Shreckengost developed a model for the US CIA to estimate heroin imports
          by integrating prevalence, crime, price, purity, and other data (Gardiner and Shreckengost 1987).
          Shreckengost (1991) applies the framework to cocaine. Levin, Hirsch, and Roberts (1975), in The
          Persistent Poppy, develop a system dynamics model of heroin use and abuse in a community based
          on a case study of the south Bronx. They use the model to explore a variety of policy options in-
          cluding demand-side policies, increased enforcement, and methadone maintenance. See also Levin,
          Hirsch, and Roberts (1978). Richardson (1983) develops a simple model to explain why aggressive
          police effort to seize street supplies of heroin actually increases drug-related crime. Goluke,
          Landeen, and Meadows (1981a, 1981b) developed a model of addictive behavior, focusing on
          alcoholism. Holder and Blose (1987) develop a model of community level policy responses to
          alcoholism. Homer et al. (1982) present a system dynamics model of (tobacco) smoking and
          analyze a variety of policies.

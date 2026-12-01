# sterman-business-dynamics-cap05-guidelines-causal-loop-diagrams

Fuente: pdf/sterman-business-dynamics-cap05-guidelines-causal-loop-diagrams.pdf (17 páginas). Texto extraído automáticamente.

---

            Chapter 5   Causal Loop Diagrams                                                   141


                The link denoted with an s is read as “X and Y move in the same direction”
            while the link denoted with an o is read as “X and Y move in the opposite direc-
            tion.” Thus Product Quality and Sales tend to move in the same direction while
            Product Price and Sales tend to move in the opposite direction.
                The s and o notation was motivated by a desire to make causal diagrams even
            easier to understand for people with little mathematical background. Which nota-
            tion is better is hotly debated. Richardson (1997) provides strong arguments
            against the use of s and 0. He notes that the statement “X and Y move in the same
            direction” is not in general correct, for the reasons stated above. The correct state-
            ment is, “If X increases, Y increases above what it would have been.” That is, a
            causal link is a contingent statement of the individual effect of a hypothesized
            change. The variables X and Y may be positively linked and yet Y may fall even as
            X increases, as other variables also affect Y. The s and o definitions also don’t
            work for stock and flow relationships. Births and population do not move in the
            same direction: a decrease in births does not cause population to decrease because
            the birth rate is an inflow to the stock of population. The correct definition is given
            in Table 5-1: for positive link polarity, if X increases, Y will always be higher than
            it would have been; for negative polarity, if X increases, Y will always be lower
                                                                   +
            than it would have been. In this book I will use the and - signs to denote link
            polarity. As a modeler you should know how to interpret the s and o notation when
                                                +
            you see it, but you should use the and - notation to denote link polarity.

5.2   GUIDELINES FOR CAUSAL LOOP DIAGRAMS
             5.2.1       Causation versus Correlation
             Every link in your diagram must represent (what you believe to be) causal rela-
             tionships between the variables. You must not include correlations between vari-
             ables. The Latin root of the word simulate, sirnulare, means “to imitate.” A system
             dynamics model must mimic the structure of the real system well enough that the
             model behaves the same way the real system would. Behavior includes not only
             replicating historical experience but also responding to circumstances and policies
             that are entirely novel. Correlations among variables reflect the past behavior of a
             system. Correlations do not represent the structure of the system. If circumstances
             change, if previously dormant feedback loops become dominant, if new policies
             are tried, previously reliable correlations among variables may break down. Your
             models and causal diagrams must include only those relationships you believe cap-
             ture the underlying causal structure of the system. Correlations among variables
             will emerge from the behavior of the model when you simulate it.
                  Though sales of ice cream are positively correlated with the murder rate, you
             may not include a link from ice cream sales to murder in your models. Instead, as
             shown in Figure 5-2, both ice cream sales and murder rise in summer and fall in
             winter as the average temperature fluctuates. Confusing correlation with causality
             can lead to terrible misjudgments and policy errors. The model on the left side of
             Figure 5-2 suggests that cutting ice cream consumption would slash the murder
             rate, save lives, and allow society to cut the budget for police and prisons.
142


FIGURE 5-2
Causal diagrams
must include
only (what you
believe to be)
genuine causal
relationships.
                           -
                  Part I1 Tools for Systems Thinking




                    Ice Cream
                      Sales
                                Incorrect



                                               Murder
                                                Rate
                                                                Ice Cream
                                                                  Sales
                                                                              Correct




                                                                              Average /
                                                                            Temperature
                                                                                              Murder
                                                                                               Rate


                                                                                              /c’

                       While few people are likely to attribute murders to the occasional double-dip
                  cone, many correlations are more subtle, and it is often difficult to determine the
                  underlying causal structure. A great deal of scientific research seeks the genuine
                  causal needles in a huge haystack of correlations: Does vitamin C cure the com-
                  mon cold? Can eating oat bran reduce cholesterol, and if it does, will your risk of
                  a heart attack drop? Does economic growth lead to lower birth rates, or is the lower
                  rate attributable to literacy, education for women, and increasing costs of child
                  rearing? Do companies with serious quality improvement programs earn superior
                  returns for stockholders? Scientists have learned from bitter experience that reli-
                  able answers to such questions are hard to come by and require dedication to the
                  scientific method-controlled experiments, randomized, double-blind trials, large
                  samples, long-term follow-up studies, replication, statistical inference, and so on.
                  In the social and human systems we often model, such experiments are difficult,
                  rare, and often impossible. Modelers must take extra care to consider whether the
                  relationships in their models are causal, no matter how strong the correlation, how
                  high the R2, or how great the statistical significance of the coefficients in a re-
                  gression may be. As the English economist Phelps-Brown (1972, p. 6) noted,
                  “Where, as so often, the fluctuations of different series respond in common to the
                  pulse of the economy, it is fatally easy to get a good fit, and get it for quite a num-
                  ber of different equations . . . Running regressions between time series is only
                  likely to deceive.”

                  5.2.2      Labeling Link Polarity
                  Be sure to label the polarity of every link in your diagrams. Label the polarity of
                  the important feedback loops in your diagrams, using the definitions in Table 5-1
                  to help you determine whether the links are positive or negative. Positive feed-
                                                                                         +
                  back loops are also called reinforcing loops and are denoted by a or R, while
                  negative loops are sometimes called balancing loops and are denoted by a - or B
                  (Figure 5-3).
                       Chapter 5   Causal Loop Diagrams                                              143



FIGURE 5-3                                                   Incorrect
Label link and loop
polarities.
Note that all linlks
are labeled and
                                             nn
                                    Sales from
                                                             Customer
                                                                                    Customer




                                       Mou
                                     Word of



                                        u
loop polarity                                                  Base                 Loss Rate
identifiers show
which loops are
positive and which
are negative.
Loop identifiers                                             Correct
are clockwise
for the clockwise
loops (and vice                                                                     Customer
versa).                                                                             Loss Rate




                       Assigning Link Polarities
                       Consider the attractiveness of a product to customers as it depends on various at-
                       tributes of the product (Figure 5-4). Assign link polarities. What feedback loops
                       might be created as product attractiveness changes the demand for the firm’s prod-
                       uct? Add these to the diagram, labeling the link and loop polarities.


                                                             Quality


                                                    Price
                                                                      Product
                                                                   Attractiveness

                                                   Delay
                                                  Delivery/’ Functionality



                       5.2.3        Determining Loop Polarity
                       There are two methods for determining whether a loop is positive or negative: the
                       fast way and the right way.
144   Part I1 Tools for Systems Thinking


      The Fast Way: Count the Number of Negative Links
      The fast way to tell if a loop is positive or negative is to count the number of
      negative links in the loop. If the number of negative links is even, the loop is posi-
      tive; if the number is odd, the loop is negative. The rule works because positive
      loops reinforce change while negative loops are self-correcting; they oppose dis-
      turbances. Imagine a small disturbance in one of the variables. If the disturbance
      propagates around the loop to reinforce the original change, then the loop is posi-
      tive. If the disturbance propagates around the loop to oppose the original change,
      then the loop is negative. To oppose the disturbance, the signal must experience a
      net sign reversal as it travels around the loop. Net reversal can only occur if the
      number of negative links is odd. A single negative link causes the signal to reverse:
      an increase becomes a decrease. But another negative link reverses the signal
      again, so the decrease becomes an increase, reinforcing the original disturbance.
      See “Mathematics of Loop Polarity” below for a formal derivation of this rule.
           The fast method always works . . . except when it doesn’t. Why might it fail?
      In a complex diagram it is all too easy to miscount the number of negative links in
      a loop. And it is easy to mislabel the polarity of links when you first draw the dia-
      gram. Counting the number of negative signs is unlikely to reveal these errors. The
      right method, carefully tracing the effect of a disturbance around the loop, will of-
      ten reveal a wrongly labeled polarity and will help you and your audience to grasp
      the meaning and mechanism of the loop. Assigning loop polarity the right way
      rather than the fast way saves time in the long run.




      The Right Way: Trace the Effect of a Change around the Loop
      The right way to determine the polarity of a loop is to trace the effect of a small
      change in one of the variables as it propagates around the loop. If the feedback ef-
      fect reinforces the original change, it is a positive loop; if it opposes the original
      change, it is a negative loop. You can start with any variable in the loop; the result
      must be the same. In the market loops shown in Figure 5-3, assume sales from
      word of mouth increase. Because the link from sales from word of mouth to the
      customer base is positive, the customer base increases. Because the link from the
      customer base back to sales from word of mouth is positive, the signal propagates
      around the loop to increase sales from word of mouth still further. The feedback ef-
      fect reinforces the original change, so the loop is positive. Turning to the other
      loop, assume a small increase in the customer loss rate. If customer losses increase,
      the customer base falls. With a lower customer base, there are fewer customers
      who can drop out. The feedback effect opposes the original change, so the loop is
      negative.
          This method works no matter how many variables are in a loop and no matter
      which variable you start with. (Identify the loop polarities for the example starting
      with customer base instead of sales from word of mouth: you should get the same
      result). You may also assume an initial decrease in a variable rather than an initial
      increase.
Chapter 5       Causal Loop Diagrams                                                145



Identifying Link and Loop Polarity
Identify and label the polarity of the links and loops in the examples shown in
Figure 5-5.




        f
      Profits
            4
                   Attractiveness

                      Of Market
                                   Number of
                                  Competitors
                                         1
                                                     r
                                                   Market
                                                   Share
                                                            Cumulative

                                                            Production   A  Unit
                                                                           costs

                        P r i c e d                            P r i c e J


            ?Pressure to Clean
               Up Environment
                                                     I
  Environmental                        CleanuD      Net                   Perceived
    Quality                                      Withdrawals             Solvency of

                                                         L                  Bank




Mathematics of Loop Polarity
When you determine loop polarity, you are calculating what is known in control
theory as the sign of the open loop gain of the loop. The term “gain” refers to the
strength of the signal returned by the loop: a gain of two means a change in a vari-
able is doubled each cycle around the loop; a gain of negative 0.5 means the dis-
turbance propagates around the loop to oppose itself with a strength half as large.
The term “open loop” means the gain is calculated for just one feedback cycle by
breaking-opening-the loop at some point. Consider an arbitrary feedback loop
consisting of n variables, xl, . . . , x,. You can calculate the open loop gain at any
point; let x1 denote the variable you choose. When you break the loop, x1 splits into
an input, xll, and output, xl0 (Figure 5-6). The open loop gain is defined as the
(partial) derivative of xl0 with respect to xll, that is, the feedback effect of a small
change in the variable as it returns to itself. The polarity of the loop is the sign of
the open loop gain:
  Polarity of loop = SGN(dx,O/dxll)                                            (5-1)
where SGN() is the signum or sign function, returning + 1 if its argument is posi-
tive and -1 if the argument is negative (if the open loop gain is zero, the SGN
function = 0:there is no loop). The open loop gain is calculated by the chain rule
from the gains of the individual links, dxi/dxi-,:
146               Part I1 Tools for Systems Thinking


FIGURE 5-6
Calculating the
open-loop gain
                                      '1   \             Break
                                                          atanythe
                                                                 point
                                                                   loop /*I                   '1'     1
of a loop

                        x2



                                                       and trace the effect
                                                       of a change around
                                                             the loop.

                                                Polarity = S G N ( ~ X ~ O / ~ X , I )




                      Since the sign of a product is the product of the signs, loop polarity is also
                  given by:
                     SGN(dx1O/dx,') = SGN(dx,'/dx,)       * SGN(dxn/dx,_1) * S G N ( ~ X , - , / ~ X , _ ~ )
                             -
                       * . . * SGN(dx2/dxI1)                                                  (5-3)
                      Using the right method to determine loop polarity by tracing the effect of a
                  small change around a loop is equivalent to calculating equation (5-3). Equation
                  (5-3) also explains why the fast method works: Since the product of two negative
                  signs is a positive sign, negative open loop polarity requires an odd number of neg-
                  ative links in the loop.


                  All Links Should Have Unambiguous Polarities
                  Sometimes people say a link can be either positive or negative, depending on other
                  parameters or on where the system is operating. For example, people often draw
                  the diagram on the left side of Figure 5-7 relating a firm's revenue to the price of
                  its product and then argue that the link between price and company revenue can be
                  either positive or negative, depending on the elasticity of demand. If demand is
                  highly elastic, a higher price means less revenue because a 1% increase in price
                  causes demand to fall more than 1%. The link would have negative polarity. If de-
                  mand is inelastic, then a l % increase in price causes demand to drop less than l %,
                  so revenues rise. The link would be positive. It appears no single polarity can be
                  assigned.
                       When you have trouble assigning a clear and unambiguous polarity to a link it
                  usually means there is more than one causal pathway connecting the two variables.
                  You should make these different pathways explicit in your diagram. In the exam-
                  ple, price has at least two effects on revenue: (1) it determines how much revenue
                  is generated per unit sold and (2) it affects the number of units sold. That is, Reve-
                  nue = Price * Sales, and (Unit) Sales depend on Price (presumably the demand
                  curve is downward sloping: Higher prices reduce sales). The proper diagram is
                     Chapter 5 Causal Loop Diagrams                                                    147



FIGURE 5-7                         Incorrect                                   Correct
Causal links
must have
unambiguous
polarity.                                        Revenue           Price                    Revenue
                         Price
Apparently
ambiguous
polarities usually
                                                                                Sales   2+
indicate the
presence of
multiple causal      shown on the right side of Figure 5-7. There is now no ambiguity about the polar-
pathways that        ity of any of the links.
should be                 The price elasticity of demand determines which causal pathway dominates. If
represented          demand is quite insensitive to price (the elasticity of demand is less than one), then
separately.          the lower path in Figure 5-7 is weak, price raises unit revenue more than it de-
                     creases sales, and the net effect of an increase in price is an increase in revenue.
                     Conversely, if customers are quite price sensitive (the elasticity of demand is
                     greater than one), the lower path dominates. The increase in revenue per unit is
                     more than offset by the decline in the number of units sold, so the net effect of a
                     price rise is a drop in revenue. Separating the pathways also allows you to specify
                     different delays, if any, in each. In the example above, there is likely to be a long
                     delay between a change in price and a change in sales, while there is little or no de-
                     lay in the effect of price on revenue.
                          Separating links with apparently ambiguous polarity into the underlying mul-
                     tiple pathways is a fruitful method to deepen your understanding of the causal
                     structure, delays, and behavior of the system.


                     Employee Motivation
                     Your client team is worried about employee motivation and is debating the best
                     ways to generate maximum effort from their people. They have drawn a diagram
                     (Figure 5-8) and are arguing about the polarity of the links. One group argues that
                     the greater the performance shortfall (the greater the gap between Required Per-
                     formance and Actual Performance), the greater the motivation of employees will
                     be. They argue that the secret of motivation is to set aggressive, even impossible
                     goals (so-called stretch objectives) to elicit maximum motivation and effort. The
                     other group argues that too big a performance shortfall simply causes frustration as
                     people conclude there is no chance to accomplish the goal, so the link to employee
                     motivation should be negative. Expand the diagram to resolve the apparent conflict
                     by incorporating both theories. Discuss which links dominate under different cir-
                     cumstances. Can you give some examples from your own experience where these
                     different pathways were dominant? How can a manager tell which pathway is
                     likely to dominate in any situation? What are the implications for goal setting in or-
                     ganizations? Actual and required performance are not exogenous but part of the
                     feedback structure. How does motivation feed back to performance, and how
                     might actual performance affect the goal? Indicate these loops in your diagram and
                     explain their importance.
148   Part I1 Tools for Systems Thinking



                   Actual                                          Required
                Performance                      +/               Performance


                                           Performance
                                             Shortfall




                                           EmpIoyee
                                           Motivation



      5.2.4 Name Your Loops
      Whether you use causal diagrams to elicit the mental models of a client group or to
      communicate the feedback structure of a model, you will often find yourself trying
      to keep track of more loops than you can handle. Your diagrams can easily over-
      whelm the people you are trying to reach. To help your audience navigate the net-
      work of loops, it’s helpful to give each important feedback a number and a name.
      Numbering the loops R1, R2, B1, B2, and so on helps your audience find each loop
      as you discuss it. Naming the loops helps your audience understand the function of
      each loop and provides useful shorthand for discussion. The labels then stand in for
      a complex set of causal links. When working with a client group, it’s often possi-
      ble to get them to name the loop. Many times, they will suggest a whimsical phrase
      or some organization-specific jargon for each loop.
           Figure 5-9 shows a causal diagram developed by engineers and managers in a
      workshop designed to explore the causes of late delivery for their organization’s
      design work. The diagram represents the behavior of the engineers trying to
      complete a project against a deadline. The engineers compare the work remaining
      to be done against the time remaining before the deadline. The larger the gap, the
      more Schedule Pressure they feel. When schedule pressure builds up, engineers
      have several choices. First, they can work overtime. Instead of the normal 50 hours
      per week, they can come to work early, skip lunch, stay late, and work through the
      weekend. By burning the Midnight Oil, they increase the rate at which they com-
      plete their tasks, cut the backlog of work, and relieve the schedule pressure (bal-
      ancing loop B l).However, if the workweek stays too high too long, fatigue sets in
      and productivity suffers. As productivity falls, the task completion rate drops,
      which increases schedule pressure and leads to still longer hours: the reinforcing
      Burnout loop R1 limits the effectiveness of overtime. Another way to complete the
      work faster is to reduce the time spent on each task. Spending less time on each
      task boosts the number of tasks done per hour (productivity) and relieves schedule
      pressure, thus closing the balancing loop B2. Discussion of the name for this loop
      was heated. The managers claimed the engineers always gold-plated their work;
      they felt schedule pressure was needed to squeeze out waste and get the engineers
      to focus on the job. The engineers argued that schedule pressure often rose so high
      that they had no choice but to cut back quality assurance and skip documentation
                      Chapter 5   Causal Loop Diagrams                                                 149


FIGURE 5-9                                                                             Time
Name and number                                                                      Remaining
your loops to                                                                            /
increase diagraim
clarity and provide
memorable lablels
for important
feedbacks.                                                                                     Work




                         Error Rate




                      of their work. They called it the Corner Cutting loop (B2). The engineers then ar-
                      gued that corner cutting is self-defeating because it increases the error rate, which
                      leads to rework and lower productivity in the long run: “Haste makes waste,” they
                      said, and schedule pressure rises further, leading to still more pressure to cut cor-
                      ners (loop R2).
                           The full model included many more loops (section 5.1 provides a closely re-
                      lated example; see also section 2.3). The names given to the loops by one group
                      (engineers) communicated their attitudes and the rationale for their behavior to the
                      managers in a clear and compelling way. The conversation did not degenerate into
                      ad hominem arguments between managers shouting that engineers just need to
                      have their butts kicked and engineers griping that getting promoted to management
                      turns your brain to [fertilizer]-the mode of discourse most common in the orga-
                      nization prior to the intervention. Participants soon began to talk about the Burnout
                      Loop kicking in and the nonlinear relationships between schedule pressure, over-
                      time, fatigue, and errors. The names for the loops made it easy to refer to complex
                      chunks of feedback structure. The concepts captured by the names gradually began
                      to enter the mental models and decision making of the managers and engineers in
                      the organization and led to change in deeply ingrained behaviors.
150                Part I1 Tools for Systems Thinking



                   5.2.5       Indicate Important Delays in Causal Links
                   Delays are critical in creating dynamics. Delays give systems inertia, can create os-
                   cillations, and are often responsible for trade-offs between the short- and long-run
                   effects of policies. Your causal diagrams should include delays that are important
                   to the dynamic hypothesis or significant relative to your time horizon. As shown in
                   chapter 11, delays always involve stock and flow structures. Sometimes it is im-
                   portant to show these structures explicitly in your diagrams. Often, however, it is
                   sufficient to indicate the presence of a time delay in a causal link without explic-
                   itly showing the stock and flow structure. Figure 5-10 shows how time delays are
                   represented in causal diagrams.
                        When the price of a good rises, supply will tend to increase, but often only af-
                   ter significant delays while new capacity is ordered and built and while new firms
                   enter the market. See also the time delays in the Burnout and Haste Makes Waste
                   loops in Figure 5-9.

                   Example: Energy Demand
                   The response of gasoline sales to price involves long delays. In the short run, gaso-
                   line demand is quite inelastic: if prices rise, people can cut down on discretionary
                   trips somewhat, but most people still have to drive to work, school, and the super-
                   market. As people realize that prices are likely to stay high they may organize car-
                   pools or switch to public transportation, if it is already available. Over time high
                   prices induce other responses. First, consumers (and the auto companies) wait to
                   see if gas prices are going to stay high enough and long enough to justify buying
                   or designing more efficient cars (a perceptual and decision-making delay of per-
                   haps a year or more). Once people have decided that the price won’t drop back
                   down any time soon, the auto companies must then design and build more efficient
                   cars (a delay of several years). Even after more efficient cars become available, the
                   vast majority of cars on the road will be inefficient, older models which are only
                   replaced as they wear out and are discarded, a delay of about 10 years. If prices
                   stay high, eventually the density of settlement patterns will increase as people
                   abandon the suburbs and move closer to their jobs. Altogether, the total delay in the
                   link between price and demand for gasoline is significantly more than a decade. As
                   the stock of cars on the road is gradually replaced with more efficient cars, and as
                   (perhaps) new mass transit routes are designed and built, the demand for gasoline
                   would fall substantially-long-run demand is quite elastic. Figure 5-11 makes
                   these different pathways for the adjustment of gasoline demand explicit.
                        Explicitly portraying the many delays between a change in price and the
                   resulting change in demand makes it easier to see the worse-before-better behavior
                   of expenditures on gasoline caused by a price increase. The bottom of Figure
                   5-11 shows the response of gasoline demand and expenditures to a hypothetical


FIGURE 5-10
Representing
delays in causal
diagrams
                       Chapter 5 Causal Loop Diagrams                                                   151


                       unanticipated step increase in the price of gasoline. In the short run gasoline
                       demand is rather inflexible, so the first response to an increase in the price of gas
                       is an increase in gasoline expenditures. As the high price persists, efficiency


FIGURE 5-11 Different time delays in the response of gasoline demand and expenditures to price
Top: The short run response to higher prices is weak, while the long run response is substantial as the
stock of cars is gradually replaced with more efficient models, and as lifestyles change.
Bottom: Resporise to a hypothetical permanent unanticipated increase in gasoline price. Consumption
slowly declines 'due to the long delays in adjusting the efficiency of automobiles and in changing
settlement patterns and mass transit routes. Expenditures therefore immediately rise and only later fall
below the initial level: a worse-before-better trade-off for consumers. Of course, as demand falls, there
would be downvvard pressure on price, possibly lowering expenditures still more, but also discouraging
further efficiency improvements. The feedback to price is deliberately ignored in the diagram.


          Price
                                                                                          Gasoline
                                                                                        Expenditures



                                       Discretionary
                                           Trips                                        Demand for
                      Short-Term
                        Price

          +
                                                                - >+ I € per
                                                                         € - Year        Gasoline
                                              Use of Existing
              Price                      +     Mass Transit
                                           Density of
                                      Settlement Patterns,
                                  + Development of New
                                      Mass Transit Routes
                            \4 Efficiency
                            +                                      Efficiency of
                                 of Carson 2_1Delay                Cars on Road
                                   Market



                                                Gasoline Price



                            L




                                                   Time
152                Part I1 Tools for Systems Thinking


                   improvements gradually cut consumption of gasoline per vehicle mile, and even-
                   tually, settlement patterns and mass transit availability will adjust to reduce the
                   number of vehicle miles driven per year. In the long run, demand adjustments more
                   than offset the price increase and expenditures fall. From the point of view of the
                   consumer, this is a worse-before-better situation. The time delays and the trade-off
                   they create help explain why it has proven so difficult, in the United States at least,
                   to increase gasoline taxes. Although the long-run benefits outweigh the short-run
                   costs, even in net present value terms, they only begin to accrue after many years.
                   Government officials focused on the next reelection campaign judge the short-run
                   costs to be politically unacceptable. In turn, they make this judgment because the
                   public is unwilling to sacrifice a little today for larger benefits tomorrow.

                   5.2.6      Variable Names
                   Variable Names Should Be Nouns or Noun Phrases
                   The variable names in causal diagrams and models should be nouns or noun
                   phrases. The actions (verbs) are captured by the causal links connecting the vari-
                   ables. A causal diagram captures the structure of the system, not its behavior-not
                   what has actually happened but what would happen if other variables changed in
                   various ways. Figure 5- 12 shows examples of good and bad practice.
                        The correct diagram states: If costs rise, then price rises (above what it would
                   have been), but if costs fall, then price will fall (below what it would have been).
                   Adding the verb “rises” to the diagram presumes costs will only rise, biasing the
                   discussion towards one pattern of behavior (inflation). It is confusing to talk of a
                   decrease in costs rising or a fall in price increases-are prices rising, rising at a
                   falling rate, or falling?

                   Variable Names Must Have a Clear Sense of Direction
                   Choose names for which the meaning of an increase or decrease is clear, variables
                   that can be larger or smaller. Without a clear sense of direction for the variables
                   you will not be able to assign meaningful link polarities.
                       On the left side of Figure 5-13 neither variable has a clear direction: If feed-
                   back from the boss increases, does that mean you get more comments? Are these


FIGURE 5-12                            Incorrect                                 Correct
Variable names
should be nouns
or noun phrases.                  n+
                          Costs Rise
                                    n+             Price Rises         costs                 Price



FIGURE 5-13                          Incorrect                                   Correct
Variable names
should have a
clear sense of
                             +-
                      Feedback
                                                        Mental
                                                                        n+
                                                                   Praise from
direction.            from the                                                                Morale
                                                        Attitude    the Boss
                        Boss
                     Chapter 5 Causal Loop Diagrams                                                    153



FIGURE 5-14                        Incorrect                                 Correct
Choose variables
whose normal
sense of direction
is positive.             costs                    Losses           costs                      Profit



                              m-
                             n+
                       Criticism               Unhappiness       Criticism                 Happiness


                     comments from the boss good or bad? And what does it mean for mental attitude
                     to increase? The meaning of the right side is clear: More praise from the boss
                     boosts morale; less praise erodes it (though you should probably not let your self-
                     esteem depend so much on your boss’ opinion).

                     Choose Variables Whose Normal Sense of Direction Is Positive
                     Variable names should be chosen so their normal sense of direction is positive.
                     Avoid the use of variable names containing prefixes indicating negation (non, un,
                     etc.; Figure 5-14).
                          Standard accounting practice is Profit = Revenue - Costs, so the better vari-
                     able name is Profit, which falls when costs rise and rises when costs fall. Likewise,
                     criticism may make you unhappy, but it is confusing to speak of rising un-
                     happiness; a better choice is the positive happiness, which may fall when you are
                     criticized and rise when criticism drops. Though there are occasional excep-
                     tions, decreasing noncompliance with this principle will diminish your audience’s
                     incomprehension.

                     5.2.7       Tips for Causal Loop Diagram Layout
                     To maximize the clarity and impact of your causal diagrams, you should follow
                     some basic principles of graphic design.

                      1. Use curved lines for information feedbacks. Curved lines help the reader
                         visualize the feedback loops.
                      2. Make important loops follow circular or oval paths.
                      3. Organize your diagrams to minimize crossed lines.
                      4. Don’t put circles, hexagons, or other symbols around the variables in causal
                         diagrams. Symbols without meaning are “chart junk” and serve only to
                         clutter and distract. An exception: You will often need to make the stock
                         and flow structure of a system explicit in your diagrams. In these cases the
                         rectangles and valves around the variables tell the reader which are stocks
                         and which are flows-they convey important information (see chapter 6).
                      5. Iterate. Since you often won’t know what all the variables and loops will be
                         when you start, you will have to redraw your diagrams, often many times,
                         to find the best layout.
154                 Part I1 Tools for Systems Thinking


FIGURE 5-15                                  If your audience was confused by
Make intermediate
links explicit to
clarify a causal                                   --
relationship.                                    Market                  Unit
                                                 Share                  costs


                            you might make the intermediate concepts explicit as follows:


                                      / Pytruccm           + Cumulative
                                                          d Production
                                                                 Experience
                                  Market                                              Unit
                                  Share                                              costs



                    5.2.8      Choose the Right Level of Aggregation
                    Causal loop diagrams are designed to communicate the central feedback structure
                    of your dynamic hypothesis. They are not intended to be descriptions of a model at
                    the detailed level of the equations. Having too much detail makes it hard to see the
                    overall feedback loop structure and how the different loops interact. Having too lit-
                    tle detail makes it hard for your audience to grasp the logic and evaluate the plau-
                    sibility and realism of your model.
                         If your audience doesn’t grasp the logic of a causal link, you should make
                    some of the intermediate variables more explicit. Figure 5-15 shows an example.
                    You might believe that in your industry, market share gains lead to lower unit costs
                    because higher volumes move your company down the learning curve faster. The
                    top panel compresses this logic into a single causal link. If your audience found
                    that link confusing, you should disaggregate the diagram to show the steps of your
                    reasoning in more detail, as shown in the bottom panel.
                         Once you’ve clarified this logic to the satisfaction of all, you often can
                    “chunk” the more detailed representation into a simple, more aggregate form. The
                    simpler diagram then serves as a marker for the richer, underlying causal structure.

                    5.2.9      Don’t Put All the Loops into
                               One Large Diagram
                    Short-term memory can hold 7 t 2 chunks of information at once. This puts a
                    rather sharp limit on the effective size and complexity of a causal map. Presenting
                    a complex causal map all at once makes it hard to see the loops, understand which
                    are important, or understand how they generate the dynamics. Resist the tempta-
                    tion to put all the loops you and your clients have identified into a single compre-
                    hensive diagram. Such diagrams look impressive-My, what a lot of work must
                    have gone into it! How big and comprehensive your model must be!-but are not
                    effective in communicating with your audience. A large, wall-filling diagram may
                    be perfectly comprehensible to the person who drew it, but to the people with
                     Chapter 5 Causal Loop Diagrams                                                   155


                     whom the author seeks to communicate, it is indistinguishable from a Jackson
                     Pollock and considerably less valuable.
                         How then do you communicate the rich feedback structure of a system without
                     oversimplifying? Build up your model in stages, with a series of smaller causal
                     loop diagrams. Each diagram should correspond to one part of the dynamic story
                     being told. Few people can understand a complex causal diagram unless they have
                     a chance to digest the pieces one at a time. Develop a separate diagram for
                     each important loop. These diagrams can have enough detail in them to show how
                     the process actually operates. Then chunk the diagrams into a simpler, high-
                     level overview to show how they interact with one another. In presentations, build
                     up your diagram piece by piece from the chunks (see sections 5.4 and 5.6 for
                     examples).

                     5.2.10       Make the Goals of Negative Loops Explicit
                     All negative feedback loops have goals. Goals are the desired state of the system,
                     and all negative loops function by comparing the actual state to the goal, then ini-
                     tiating a corrective action in response to the discrepancy. Make the goals of your
                     negative loops explicit. Figure 5-16 shows two examples. The top panel shows a
                     negative loop affecting the quality of a company’s product: the lower the quality,
                     the more quality improvement programs will be started, and (presumably) the de-
                     ficiencies in quality will be corrected. Making goals explicit encourages people to
                     ask how the goals are formed. The goals in most systems are not given exoge-
                     nously but are themselves part of the feedback structure. Goals can vary over time
                     and respond to pressures in the environment. In the example, what determines the


FIGURE 5-16                   Incorrect                                  Correct
Make the goals of
negative loops                                                                              Desired
                          +    Product                   +    Product
explicit.
Huiman agency or
natural processes
can determine                                                                  Quality
goals.
 Top: The goal alf                                        Quality
the loop is                Improvement                 Improvement
determined by                Programs                    Programs +
management
decision.                                                    Coffee                         Room
                                                           Temperature                   Temperature
The  laws of
Bottom:                ( i e GCoffee
                               t u r e 1
thermodynamics
determine the goal                                              4   B)       Temperature
                                                                              Difference
of the loop.
                              Cooling Rate   +
                                                             Cooling
                                                              Rate       +
156   Part I1 Tools for Systems Thinking


      desired level of product quality? The CEO’s edict? Benchmarking studies of com-
      petitor quality? Customer input? The company’s own past quality levels? When the
      goal is explicit these questions are more likely to be asked and hypotheses about
      the answers can be quickly incorporated in the model.
           Making the goals of negative loops explicit is especially important when the
      loops capture human behavior. But often it is important to represent goals explic-
      itly even when the loop does not involve people at all. The second example por-
      trays the negative feedback by which a cup of coffee cools to room temperature.
      The rate of cooling (the rate at which heat diffuses from the hot coffee to the sur-
      rounding air) is roughly proportional to the difference between the coffee temper-
      ature and room temperature. The cooling process stops when the two temperatures
      are equal. This basic law of thermodynamics is made clear when the goal is shown
      explicitly.
           There are exceptions to the principle of showing the goals of negative loops.
      Consider the death rate loop in Figure 5- 1. The goal of the death rate loop is im-
      plicit (and equal to zero: in the long run, we are all dead). Your models should not
      explicitly portray the goal of the death loop or the goals of similar decay processes
      such as the depreciation of capital equipment.



      5.2.11       Distinguish between Actual and
                   Perceived Conditions
      Often there are significant differences between the true state of affairs and the
      perception of that state by the actors in the system. There may be delays caused by
      reporting and measurement processes. There may be noise, measurement error,
      bias, and distortions. In the quality management example shown in Figure 5-16,
      there may be significant delays in assessing quality and in changing management’s
      opinion about product quality. Separating perceived and actual conditions helps
      prompt questions such as How long does it take to measure quality? To change
      management’s opinion about quality even after the data are available? To im-
      plement a quality improvement program? To realize results? Besides the long time
      delays, there may be bias in the reporting system causing reported quality to differ
      systematically from quality as experienced by the customer. Customers don’t file
      warranty claims for all problems or report all defects to their sales representative.
      Sales and repair personnel may not report all customer complaints to the home
      office. There may be bias in senior management’s quality assessment because sub-
      ordinates filter the information that reaches them. Some auto executives are pro-
      vided with the latest models for their personal use; these cars are carefully selected
      and frequently serviced by company mechanics. Their impression of the quality of
      their firm’s cars will be higher than that of the average customer who buys off the
      lot and keeps the car for 10 years. The diagram might be revised as shown in
      Figure 5-17. The diagram now shows how management, despite good inten-
      tions, can come to hold a grossly exaggerated view of product quality, and you are
      well positioned for a discussion of ways to shorten the delays and eliminate the
      distortions.
                 Chapter 5 Causal Loop Diagrams                                                    157



FIGURE 5-17                              Bias in
Distinguish                             Reporting
between actual                           System
and perceived
conditions.                                                                          Management

                          Product
                          Quality
                                                      Product
                                                      Quality                 +      Bias Toward
                                                                                  6High Quality


                                                                    Management
                                                                    Perception of
                        Delay                                      Product Quality      Desired
                                                                                        Product
                                  Quality                                                Quality
                                Improvement                       Shortfall       +




                                  Programs




5.3     PROCESS POINT:
        DEVELOPING CAUSAL DIAGRAMS FROM INTERVIEW DATA
                 Much of the data a modeler uses to develop a dynamic hypothesis comes from in-
                 terviews and conversations with people in organizations. There are many tech-
                 niques available to gather data from members of organizations, including surveys,
                 interviews, participant observation, archival data, and so on. Surveys generally do
                 not yield data rich enough to be useful in developing system dynamics models. In-
                 terviews are an effective method to gather data useful in formulating a model, ei-
                 ther conceptual or formal. Semistructured interviews (where the modeler has a set
                 of predefined questions to ask but is free to depart from the script to pursue av-
                 enues of particular interest) have proven to be particularly effective.
                      Interviews are almost never sufficient alone and must be supplemented by
                 other sources of data, both qualitative and quantitative. People have only a local,
                 partial understanding of the system, so you must interview all relevant actors, at
                 multiple levels, including those outside the organization (customers, suppliers,
                 etc.). Interview data is rich, including descriptions of decision processes, internal
                 politics, attributions about the motives and characters of others, and theories to ex-
                 plain events, but these different types of information are mixed together. People
                 both know more than they will tell you and can invent rationales and even inci-
                 dents to justify their beliefs, providing you with “data” they can’t possibly know
                 (Nisbett and Wilson 1977). The modeler must triangulate by using as many sources
                 of data as possible to gain insight into the structure of the problem situation and the
                 decision processes of the actors in it. An extensive literature provides guidance in
                 techniques for qualitative data collection and analysis; see, for example, Argyris et
                 al. (1985), Emmerson et al. (1995), Glaser and Strauss (1967), Kleiner and Roth
                 (1997), March et al. (1991), Morecroft and Sterman (1994), Van Maanen (1988),
                 and Yin (1994).

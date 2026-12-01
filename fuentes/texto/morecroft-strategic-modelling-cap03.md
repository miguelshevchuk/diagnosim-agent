# morecroft-strategic-modelling-cap03

Fuente: pdf/morecroft-strategic-modelling-cap03.pdf (28 páginas). Texto extraído automáticamente.

---

Chapter 3
Modelling Dynamic Systems
 Asset Stock Accumulation

 The Coordinating Network

 Modelling Symbols in Use: A Closer Look at Drug-related Crime

 Equation Formulations

 Experiments with the Model of Drug-related Crime

 Benefits of Model Building and Simulation




Causal loops diagrams are very effective for expanding the boundary of your
thinking and for communicating important feedbacks. However, they are not
especially good as the basis for a full-blown model and simulator that
computes dynamics and performance through time. For a working model, we
need better resolution of the causal network. It turns out, not surprisingly, that
there is more to causality and dynamics than words and arrows alone. The
main new concepts required to make simulators are introduced in this chapter.
They transform a simple sketch of causality into a portrait (or better still an
animation) that brings feedback loops to life, by specifying the realistic
processes that lie behind causal links as the basis for an algebraic model and
simulator.



Asset Stock Accumulation
Asset stock accumulation is a very important idea in system dynamics, every
bit as fundamental as feedback and in fact complementary to it. You can’t have
one without the other. Asset stocks accumulate change. They are a kind of
memory, storing the results of past actions. When, in a feedback process, past
decisions and actions come back to influence present decisions and actions
they do so through asset stocks. Past investment accumulates in capital stock –
the number of planes owned by an airline, the number of stores in a
supermarket chain, the number of ships in a fishing fleet. Past hiring
accumulates as employees – nurses in a hospital, operators in a call centre,
64 Asset Stock Accumulation
           players in a football squad, faculty in a university. Past production
           accumulates in inventory and past sales accumulate in an installed base.

           All business and social systems contain a host of different asset stocks or
           resources that, when harnessed in an organisation, deliver its products and
           services. Crucially, the performance over time of an enterprise depends on the
           balance of these assets and resources (Warren, 2002; 2008). An airline with
           lots of planes and few passengers is out of balance and unprofitable. Empty
           seats bring no revenue. A factory bulging with inventory while machines lie
           idle is out of balance and underperforming. Inventory is expensive.

           To appreciate how such imbalances occur we first need to understand the
           nature of asset stock accumulation – how assets build and decay through time.
           A process of accumulation is not the same as a causal link. Accumulations
           change according to their inflows and outflows in just the same way that water
           accumulates in a bathtub. If the inflow is greater than the outflow then the
           level gradually rises. If the outflow is greater than the inflow then the level
           gradually falls. If the inflow and outflow are identical then the level remains
           constant. This bathtub feature of assets in organisations is depicted using the
           symbols in Figure 3.1. Here an asset stock or resource is shown as a rectangle,
           partially filled. On the left there is an inflow comprising a valve or tap
           superimposed on an arrow. The arrow enters the stock and originates from a
           source, shown as a cloud or pool. A similar combination of symbols on the
           right represents an outflow. In this case, the flow originates in the stock and
           ends up in a sink (another cloud or pool). The complete picture is called a
           stock and flow network.

                                                  strategic asset
                                                   or resource

                          source                                                 sink
                                        inflow                      outflow
                   Figure 3.1 Asset stock accumulation in a stock and flow network


           Consider, for example, a simple network for university faculty as shown in
           Figure 3.2. Let’s forget about the distinction between professors, senior
           lecturers and junior lecturers and call them all instructors.


                                                 instructors


                                                                         ~
                                recruitment                           turnover
                   Figure 3.2 A simple stock and flow network for university faculty
                                 Chapter 3  Modelling Dynamic Systems 65

Instructors teach, write and do research. The stock in this case is the total
number of instructors. The inflow is the rate of recruitment of new faculty –
measured say in instructors per month, and the outflow is turnover – also
measured in instructors per month. The source and sink represent the
university labour market, the national or international pool of academics from
which faculty are hired and to which they return when they leave. The total
number of instructors in a university ultimately depends on all sorts of factors
such as location, reputation, funding, demand for higher education and so on.
But the way these factors exert their influence is through flow rates. Asset
stocks cannot be adjusted instantaneously no matter how great the
organisational pressures. Change takes place only gradually through flow
rates. This vital inertial characteristic of stock and flow networks distinguishes
them from simple causal links.



Accumulating a ‘Stock’ of Faculty
at Greenfield University
The best way to appreciate the functioning of stocks and flows is through
simulation. Luckily it is only a small step from a diagram like Figure 3.2 to a
simulator. In the learning support folder for Chapter 3, find the model called
‘Stock Accumulation – Faculty’ and open it. A stock and flow network just like
Figure 3.2 will appear on the screen. To make this little network run each
variable must be plausibly quantified. Imagine a new university called
Greenfield. There is a small campus with some pleasant buildings and
grounds, but as yet no faculty. The model is parameterised to fit this situation.
Move the cursor over the stock of instructors. The number zero appears
meaning there are no instructors at the start of the simulation. They will come
from the academic labour market. Next move the cursor over the valve symbol
for recruitment. The number five appears. This is the number of new
instructors the Vice Chancellor and Governors plan to hire each month. Finally
move the cursor over the symbol for turnover. The number is zero. Faculty are
expected to like the university and to stay once they join. So now there is all
the numerical data to make a simulation: the starting size of the faculty (zero),
intended recruitment (five per month) and expected turnover (zero per
month).

Press the ‘Run’ button. What you see is stock accumulation as the ‘bathtub’ of
instructors gradually fills up. This steady increase is exactly what you expect
if, each month, new instructors are hired and nobody leaves. Now double
select the graph icon. A chart appears – a colour version of Figure 3.3 – that
plots the numerical values through time of instructors (line 1), recruitment
(line 2) and turnover (line 3). The horizontal time axis spans 12 months. The
66 Asset Stock Accumulation
           number of instructors begins at zero and builds steadily to 60 after 12
           simulated months. Meanwhile recruitment remains steady at five instructors
           per month and turnover is zero throughout. Numerically the simulation is
           correct and internally consistent. Recruitment at a rate of five instructors per
           month for 12 months will, if no one leaves, result in a faculty of 60 people.
           That’s all very obvious, and in a sense, stock accumulation is no mystery. It is
           simply the result of taking the numerical difference, period by period,
           between the inflow and the outflow and adding it to the stock size. An
           equation shows the simple arithmetic involved:


                    instructors(t) = instructors(t − dt) + (recruitment − turnover) ∗ dt
                    INIT instructors = 0



                1: instructors             2: recruitment                3: turnover
           1:            80
            ]
           2:
           3:
                         20




                                                                                       1
           1:           40
            ]
           2:
           3:           10
                                                               1

                                  2              2                   2                     2
                                             1

           1:             0
            ]
           2:
           3:             0
                              1       3              3                   3                     3
                           0.00           3.00               6.00                9.00              12.00
           Page 1                                           Months


                 Figure 3.3 Faculty size at Greenfield University – a 12-month simulation



           Here, the number of instructors at time t (this month) is equal to the number
           of instructors at time t−dt (last month) plus the difference between
           recruitment and turnover for an interval of time dt. The interval is a slice of
           time convenient for the calculation, the so-called delta-time dt. So if dt is equal
           to one month then the calculation is a monthly tally of faculty. The initial
           value of instructors is set at zero.

           All stock accumulations have the same mathematical form, no matter whether
           they represent tangible assets (machines, people, planes) or intangible assets
           (reputation, morale, perceived quality). The relationship between a stock and
           its flows is cumulative and naturally involves time. It is not the same as a
                                      Chapter 3  Modelling Dynamic Systems 67

simple causal link.1 The stock of instructors accumulates the net amount of
recruitment and turnover through time. Mathematically speaking, the stock
integrates its inflow and outflow. The process is simple to express, but the
consequences are often surprising.

To illustrate, let’s investigate a 36-month scenario for Greenfield University.
Recruitment holds steady at five instructors per month throughout, but after
12 months some faculty are disillusioned and begin to leave. To see just how
many leave double select the ‘turnover icon’. A chart appears that shows the
pattern of turnover across 36 months. Now select the ‘Points’ tab to display a
table of the corresponding numerical values at intervals of three months. For a
period of 12 months, turnover is zero and faculty are content. Then people
start to leave, at an increasing rate. By month 15 turnover is two instructors
per month, by month 18 it is four instructors per month and by month 21 it is
six instructors per month. The upward trend continues to month 27 by which
time faculty are leaving at a rate of ten per month. Thereafter turnover settles
and remains steady at ten instructors per month until month 36. (As an aside it
is worth noting this chart is just an assumption about future turnover
regardless of the underlying cause. In reality instructors may leave Greenfield
University due to low pay, excess workload, lazy students, etc. Such
endogenous factors would be included in a complete feedback model.)

To investigate this new situation, it is first necessary to extend the simulation
to 36 months. Close the turnover chart by selecting the small grey arrow in the
left margin of the Graph display window. Then find ‘Run Specs’ in the
pull-down menu called ‘Run’ at the top of the screen. A window appears
containing all kinds of technical information about the simulation. In the top
left, there are two boxes to specify the length of simulation. Currently the
simulator is set to run from 0 to 12 months. Change the final month from 12 to
36 and select ‘OK’. You are ready to simulate. However, before proceeding,
first sketch on a blank sheet of paper the faculty trajectory you expect to see.
A rough sketch is fine – it is simply a benchmark against which to compare
model simulations. Now select the ‘Run’ button. You will see the ‘bathtub’ of
faculty fill right to the top and then begin to empty, ending about one-quarter
full. If you watch the animation very carefully you will also see movement in
the dial for turnover. The dial is like a speedometer – it signifies the speed or
rate of outflow. Now move the cursor over the ‘turnover icon’. A miniature
time chart appears showing the assumed pattern of turnover. Move the cursor
over ‘recruitment’ and another miniature time chart appears showing the



1 For more ideas on stock accumulation see Sterman (2000), Chapter 6, ‘Stocks and Flows’, Warren

(2002), Chapter 2, ‘Strategic Resources – the Fuel of Firm Performance’ and Chapter 7, ‘The Hard
Face of Soft Factors – the Power of Intangible Resources’.
68 Asset Stock Accumulation
           assumed steady inflow of new faculty from hiring. Finally, move the cursor
           over the ‘stock of instructors’. The time chart shows the calculated trajectory of
           faculty resulting from the accumulation of recruitment (the inflow) net of
           turnover (the outflow).

                    1: instructors                2: recruitment                3: turnover
           1:                80
                                                                      1
           2:
           3:   ]            20



                                                                                              1
                                                    1
           1:               40
                                                                                                      3
           2:
           3:   ]           10

                                                                                3
                                       2                2                   2                     2


           1:                 0
                                  1                         3
           2:
           3:   ]             0            3
                               0.00              9.00              18.00                27.00             36.00
           Page 1                                                  Months


                     Figure 3.4       Faculty size at Greenfield University – a 36-month simulation



           All three trajectories can be seen in more detail by double selecting the ‘graph
           icon’. The chart in Figure 3.4 appears. Study the time path of instructors
           (line 1). How does the shape compare with your sketch? For 12 months, the
           number of instructors grows in a straight line, a simple summation of steady
           recruitment (line 2). Then turnover begins to rise (line 3). The faculty
           therefore grows less quickly. By month 20 turnover reaches five instructors
           per month, exactly equal to recruitment, and line 3 crosses line 2. The process
           of accumulation is perfectly balanced. New faculty are arriving at the same rate
           that existing faculty are leaving. The number of instructors therefore reaches a
           peak. Beyond month 20 turnover exceeds recruitment and continues to rise
           until month 27 when it reaches a rate of ten instructors per month, twice the
           recruitment rate. The faculty shrinks even though turnover itself stabilises.

           Notice that although the number of instructors gently rises and falls, neither
           the inflow nor the outflow follows a similar pattern. The lack of obvious visual
           correlation between a stock and its flows is characteristic of stock
           accumulation and a clear sign that the process is conceptually different from a
           simple causal link. You can experience more such mysteries of accumulation
           by redrawing the turnover graph and re-simulating. Double select the turnover
           icon and then hold down the mouse button as you drag the pointer across the
                                         Chapter 3  Modelling Dynamic Systems 69

surface of the graph. A new line appears and accordingly the numbers change
in the associated table. With some fine-tuning you can create a whole array of
smooth and plausible turnover trajectories to help develop your understanding
of the dynamics of accumulation. One interesting example is a pattern similar
to the original but scaled down, so the maximum turnover is no more than five
instructors per month.



Asset Stocks in a Real Organisation – BBC
World Service
Figure 3.5 shows the asset stocks from a model of BBC World Service, created
in a series of meetings with an experienced management team.



                                                                                                 l
  £                                                              Programme
                        Staff                                      Quality                       i
  £                                                 Increase                    Loss of
          Staff                       Staff                                                      s
          hiring                      quits         in quality                  quality
  £
                                                                                                 t
  £
                       Studios                                   Languages                       e
  £
         Opening                     Closing       Increase in               Reduction of        n
  £      studios                     studios       languages                 languages
                                                                                                 e
  £
                       Corres-                                     Trans-
                                                                                                 r
                      pondents                                     mitters
                                                                                                 s
         Hiring                        Firing       Purchase                   Scrappage
         Corres-                      Corres-    of transmitters             of transmitters
        pondents                     pondents
Figure 3.5 Asset stocks at BBC World Service
Source: Morecroft, J.D.W., 1999, Visualising and Rehearing Strategy, Business Strategy Review,
10(3) 17–32. Blackwell Publishing.


World Service is a renowned international radio broadcaster specialising in
news and current affairs. At the time of the study in the mid-1990s, the
organisation was broadcasting over 1200 hours of programming per week in
44 languages from 50 transmitters that reached 80% of the globe. It had 143
million listeners, an audience double its nearest rival. Although World Service
is a part of the BBC, it was (at the time) separately funded by the British
Foreign and Commonwealth Office (FCO), with a budget in the mid-1990s of
£180 million per year.
70 The Coordinating Network
           The model was developed and used to explore 10-year strategy scenarios and
           to support the organisation’s bid to government for future funding (Delauzun
           and Mollona, 1999). For this purpose, World Service was conceived as a
           dynamical system in which public funds from Government on the left are
           deployed in various ways to build assets that collectively attract listeners on
           the right. There is a rich mix of tangible and intangible assets. The tangibles
           include staff and studios located at Bush House, the former headquarters of
           World Service on the Strand in London. There are also foreign correspondents
           stationed in the numerous countries that receive World Service broadcasts, and
           an international network of transmitters (short-wave, medium-wave and FM)
           that beam programmes to listeners across the globe. (There was no internet
           radio back then, though if one were to update the model it would be possible
           to add a new asset stock to represent online capacity.) The intangibles include
           the portfolio of languages as well as soft yet vital factors such as programme
           quality, programme mix and editorial reputation. A successful broadcaster like
           World Service builds and maintains a ‘balanced’ portfolio of tangible and
           intangible assets that attract enough of the right kind of listeners at reasonable
           cost. Behind the scenes there is a complex coordinating network of feedback
           loops that mimic the broadcaster’s operating policies and strive to maintain an
           effective asset balance. Parts of the structure are presented later in this
           chapter, but, for now, the purpose is simply to show a practical example of
           stocks and flows in a real business.



           The Coordinating Network
           Feedback loops are formed when stock and flow networks interact through
           causal links, in other words when the inflows and outflows of one asset stock
           depend, directly or indirectly, on the state or size of other asset stocks. In
           principle, all the stocks and flows in an organisation are mutually dependent
           because conditions in one area or function may cause or require changes
           elsewhere. For example, in BBC World Service the more staff employed, the
           more hours are available for programme making. This extra staff effort results
           in a gradual increase in programme quality. Better programmes eventually
           attract more listeners. In this case, the stock of staff affects the inflow to
           programme quality (an intangible asset) that in turn affects the inflow to the
           stock of listeners. Coordination is achieved through a network that relays the
           effect, direct or indirect, of particular stocks on a given flow.

           The symbols used for the coordinating network are shown on the left of
           Figure 3.6. A causal link is drawn as an arrow with a solid line, exactly the
           same as in a causal loop diagram. An information flow is drawn as an arrow
           with a dotted line. It too depicts an influence of one variable on another,
                                 Chapter 3  Modelling Dynamic Systems 71

though in a subtly different way than the effect transmitted by a
causal link.




                   causal link

                   information flow

                   converter




 Figure 3.6 Symbols in the coordinating network that connects stocks and flows



A converter represents a process that converts inputs into an output and is
depicted as a circle. Converters receive causal links or information flows and
transform them according to whatever rules, physical laws or operating
policies apply. In a simulator there is an equation behind each converter that
specifies the rules. For example, a converter to represent water temperature in
a shower model receives, as inputs, flows of hot and cold water. The converter
combines these inputs to yield the water temperature. The process can be
expressed quantitatively in an equation, derived from physical laws, that
computes water temperature as a function of the flows of hot and cold water.
Another example is a converter to represent the relative price of two
competing products, say well-known brands of beer. In this case the converter
receives information about the shelf price of each beer and then computes
the ratio.

The diagram on the right of Figure 3.6 shows how all the symbols fit together.
In this illustration there are two stock and flow networks joined by a
coordinating network containing three converters. This assembly is a feedback
representation because the two flow rates not only accumulate into the two
stocks but are themselves regulated by the magnitude of the stocks. The
picture can readily be extended from two to 20 stocks or more depending on
the complexity of the situation at hand. No matter how large the picture, it
captures an elaborate process of bootstrapping that arises from nothing more
than cause, effect, influence and accumulation found in all organisations.
72 Modelling Symbols in Use: A Closer Look at Drug-related Crime

            Modelling Symbols in Use: A Closer Look
            at Drug-related Crime
            To see all the modelling symbols in use we revisit the problem of drug-related
            crime from Chapter 2.2 Recall the original intention was to identify systemic
            factors that explain growth in drug-related crime despite the drug busting
            efforts of police. Figure 3.7 shows the sectors of society involved and one
            important feedback loop, a reinforcing crime spiral.



                                                                          COMMUNITY




                                                           WORLD
                                                                                               POLICE
                                                           OF THE
                                                                                             DEPARTMENT
                                                         DRUG USERS
                                  drug-related
                                 + crime

                                                    +                       STREET
                       + price      Crime        call for                  MARKET
                        +           spiral    police action               FOR DRUGS
             demand                    R
                                                    +
                                               drug
                             supply           seizures
                                –
                            Figure 3.7       Drug-related crime – sectors and causal loop


            There are four sectors: the community itself (suffering from crime), the police
            department (trying to control crime), the street market for drugs and the world
            of the drug user. A simulatable model of this situation represents the stock
            accumulations, causal links, information flows and operating policies that lie
            behind the reinforcing crime spiral. The model is presented sector by sector.

            Figure 3.8 shows the causal links in the community. The community is
            concerned about drug-related crime and raises its collective concern through a
            call for police action. Notice that each concept is accompanied by units of
            measure that help ground the model and subsequently aid quantification. The


            2 Another way to gain familiarity with the modelling symbols is to work through the iThink tutorial

            in the learning support folder for Chapter 3. You will build a tiny model of population dynamics,
            develop equations and simulate it. Please bear in mind that you are unable to save the model
            because the licence for the software that accompanies the book does not allow newly-built models
            to be saved. But that doesn’t matter in this exercise – the point is to gain familiarity with symbols
            and conventions of visual modelling in system dynamics.
                                       Chapter 3  Modelling Dynamic Systems 73

search for practical and consistent units of measure is an important modelling
and thinking discipline. Drug-related crime is expressed as incidents per
month. A practical measure of the community’s ‘call for police action’ is
complaints per month. The link here is the same as in the causal loop
diagram, but the difference in units between the cause and the effect shows
the need for another concept, community sensitivity to crime, to operationalise
the original link. Community sensitivity can be thought of in terms of
complaints per incident. A community that is very sensitive to crime will
generate more complaints per incident than a community resigned or
indifferent to crime, thereby bringing to bear more pressure for police action.

                                             Community Sensitivity
                                                   to Crime
                                             complaints per incident
                    Drug-related
                        Crime
                 incidents per month



                                                                  Call for
                                                               Police Action
                                                            complaints per month
                     Figure 3.8 Community reaction to crime

Figure 3.9 takes us inside the police department. Notice that the police
department converts the call for police action (in complaints per month) into
drug seizures (in kg per month).

            Call for
         Police Action
          complaints                                     Indicated Allocation
          per month                                            of Police
                                                             police officers



                 Time to                                            Number of Police
                Move Staff                                          Allocated to Drug
                 months                                                  Busting
                                        Change in                     police officers
                                        Allocation
                                         of Police
                                       police officers
                                        per month

                                                                    Police Effectiveness
                                                                      in Drug Busting
                                                                   kg per officer per month
                               Drug Seizures
                                kg per month
                     Figure 3.9 Inside the Police Department

In the causal loop diagram, this conversion of complaints into seizures is
achieved in a single causal link. The stock-and-flow diagram reveals the
operating detail behind the link. In the middle of the diagram there is a stock
74 Modelling Symbols in Use: A Closer Look at Drug-related Crime
            accumulation representing the number of police allocated to drug busting. The
            policy controlling the allocation of police is in the top half of the diagram and
            is a typical goal-seeking adjustment process. Call for police action leads to an
            indicated allocation of police – the number of police officers deemed
            necessary to deal with the drug problem. This goal is implemented by
            reallocating police between duties. The change in allocation of police
            (measured in police officers per month) depends on the difference between
            the indicated allocation, the current number of police allocated to drug busting
            and the time it takes to move staff. In reality the process of reallocating police
            takes time and organisational effort, all of which is captured by the stock and
            flow network for number of police. Incidentally, the ‘cloud’ on the left of this
            network represents the total pool of police in the department, currently
            working on other duties, who might be called into drug busting.3 The amount
            of drug seizures is proportional to the number of police allocated. To
            operationalise this link it is necessary to introduce a new concept, ‘police
            effectiveness in drug busting’, measured in kilograms per officer per month – a
            kind of drug busting productivity.

                                                   Change in
                                                   Street Price
                                                £ per kg per month

                                                                             Street Price
                                                                               £ per kg




                              Pressure for                     Supply of Drugs
                             Price Change                         on Street
                           fraction per month                   kg per month              Drug
                                                                                        Seizures
                                                                                      kg per month



                      Demand for                    Drug
                         Drugs                  Supply Gap
                      kg per month              kg per month
                                                                        Total Supply of Drugs
                                                                              kg per month
                                     Figure 3.10 The street market for drugs

            The street market for drugs adjusts the street price of drugs according to the
            supply and demand of drugs, as shown in Figure 3.10. The supply of drugs on


            3 By using a cloud symbol we assume that the pool of police officers assigned to duties other than

            drug busting is outside the boundary of the model. If for some reason we wanted to track the
            number of officers in this pool, then the cloud symbol would be replaced by a stock accumulation
            with its own initial number of officers. It would then be apparent from the diagram that shifting
            more officers to drug busting reduces the number available to work on other duties.
                                   Chapter 3  Modelling Dynamic Systems 75

the street is equal to the total supply of drugs less drug seizures. The drug
supply gap is the difference between demand for drugs and supply on the
street (all measured in kilograms per month). The existence of a supply gap
generates pressure for price change, which in turn drives the change in street
price that accumulates in the street price (measured in £ per kilogram). The
pricing ‘policy’ here is informal – an invisible hand. Note there is no target
price. The price level continues to change as long as there is a difference
between supply and demand.

In Figure 3.11 we enter the world of drug-dependent users with an addiction
and craving that must be satisfied at all costs, even if it involves crime. Addicts
need funds (in £ per month) to satisfy their addiction. In a given geographical
region the funds required by addicts are proportional to their collective
demand for drugs (in kilograms per month) and the prevailing street price (in
£ per kilogram).

                                          Drug-related
                                             Crime
                Average Yield         incidents per month
              Per Crime Incident
                 £ per incident



                                                      Funds Required
                                                    to Satisfy Addiction
                                                        £ per month



                         Demand for Drugs
                           kg per month


                                               Street Price
                                                 £ per kg
                       Figure 3.11 World of the drug users

Drug-related crime is the amount of crime (in incidents per month) necessary
to raise the funds required. This conversion of funds into crime depends also
on the average yield per crime incident (measured in £ per incident), which is
a measure of criminal productivity and reflects the wealth of the burgled
community.



Equation Formulations
The final step in developing a simulator is to write algebraic equations.
Diagrams are a good starting point because they show all the variables that
76 Equation Formulations
           must appear in the equations. Nevertheless, there is skill in writing good
           algebra in a way that properly captures the meaning of the relationships
           depicted.


           Drug-related Crime
           Consider the formulation of drug-related crime. We know from the diagram
           that drug-related crime depends on the funds required (by addicts) to satisfy
           their addiction and on the average yield per crime incident. These two
           influences are reproduced in Figure 3.12, but how are they combined in an
           equation? Should they be added, subtracted, multiplied or divided? The top
           half of Figure 3.12 is a plausible formulation where drug-related crime is equal
           to funds required divided by average yield. This ratio makes sense. We would
           expect that if addicts require more funds they will either commit more crimes
           or else operate in a neighbourhood where the yield from each crime is greater.
           Hence, funds required appears in the numerator and average yield in the
           denominator. The ratio expresses precisely and mathematically what we have
           in mind.

                           Drug-Related                   Funds Required           Average Yield
                           Crime                    =     to Satisfy Addiction     Per Crime Incident
                           [incidents/month]              [£/month]                [£/incident]


                Dimensional Analysis
                Left hand side: [incidents/month]
                Right hand side: [£/month]/[£/incident] = [£/month]*[incident/£] = [incidents/month]



                                                                                Drug-related
                                                                                   Crime
                                                                             incidents per month




                                                          Average Yield
                                                        Per Crime Incident
                                                           £ per incident
                                                                                       Funds Required
                                                                                     to Satisfy Addiction
                                                                                         £ per month
                         Figure 3.12 Equation formulation for drug-related crime

           An alternative formulation, such as the product of ‘funds required’ and
           ‘average yield’, contradicts common sense and logic. A simple numerical
           example shows just how ludicrous such a multiplicative formulation would be.
           Let’s suppose there are 10 addicts in a neighbourhood and collectively they
           require £1000 per month to satisfy their addiction. On average, each crime
                                        Chapter 3  Modelling Dynamic Systems 77

incident yields £100. A multiplicative formulation would imply that
drug-related crime in the neighbourhood is (1000 ∗ 100), in other words one
hundred thousand – which is numerically implausible and wrong. The correct
formulation results in (1000/100), or 10 incidents per month.

There are numerous guidelines for equation formulation to help modellers
write good algebra that means what they intend. One of the most useful is to
ensure dimensional consistency among the units of measure in an equation.
This guideline is always useful in situations like the one above where the main
formulation challenge is to pick the right arithmetical operation. Dimensional
consistency requires that the units of measure on left and right of an equation
match. In this case, ‘drug-related crime’ on the left is measured in incidents
per month. So the operation on the right must combine ‘funds required’ and
‘average yield’ in such a way as to create incidents per month. Taking the ratio
of funds required [£/month] to average yield [£/incident] achieves this
outcome, as shown in the inset of Figure 3.12. No other simple arithmetic
operator such as +, −, or ∗ leads to this result. For example, the units of
measure for a multiplicative formulation would be £2 per month per incident,
a bizarre and meaningless metric that reveals a fatal formulation error.



Funds Required to Satisfy Addiction
The formulation for funds required is shown in Figure 3.13. We know from
the diagram that ‘funds required’ depends on demand for drugs and the street
price.

   Funds Required                  Demand for        Established Street Price
   to Satisfy Addiction
                          =        Drugs          * [£/kg]
   [£/month]                       [kg/month]




            Dimensional Analysis
            Left hand side: [£/month]
            Right hand side: [kg/month]*[£/kg] = [£/month]


                                                                         Funds Required
                                                                         to Satisfy Addiction
                                                                         £ per month




                                          Demand for
                                          Drugs
                                          kg per month                          Street Price
                                                                                £ per kg

                       Figure 3.13 Formulation of funds required
78 Equation Formulations
           The greater the demand, or the higher the street price, the more funds
           required. Moreover, a combination of greater demand and higher street price
           calls for even more funds and therefore suggests a multiplicative formulation.
           Thus, the equation for ‘funds required’ is expressed as the product of demand
           for drugs and the street price. A dimensional analysis shows the units of
           measure are consistent in this formulation.



           Street Price and Price Change
           The street price of drugs is a stock that accumulates price changes. The
           change in street price is a function of street price itself and ‘pressure for price
           change’. This pressure depends on the drug supply gap, in other words
           whether there is an adequate supply of drugs on the street. The diagram and
           corresponding equations are shown in Figure 3.14.


           Street Price{this month}       = Street Price{last month} + dt * Change in Street Price{during month}
           £/kg                             £/kg                      month                          £/kg/month

           Change in        =        Pressure for
           Street Price              Price Change       *   Street Price
           £/kg/month                fraction/month         £/kg


           Pressure for                               Drug
                                     Graphical                                   Change in
           Price Change          =                    Supply Gap
                                     function of                                 Street Price
           fraction/month                             kg/month                £ per kg per month

                          0.25

           Pressure for
                            0                                                                      Street Price
           Price Change
                                                                                                     £ per kg

                      -0.25
                                            0                                                 Pressure for
                                      Drug Supply Gap                                        Price Change
                                                                                           fraction per month
                                                                        Drug
                                                                     Supply Gap
                                                                     kg per month
                             Figure 3.14 Formulation of street price and price change


           The first equation is a standard formulation for a stock accumulation. The
           street price this month is equal to the price last month plus the change in price
           during the month. The change in street price arises from informal, covert
           trading of illegal drugs on street corners. It is an important formulation that
           depends both on street price itself and the pressure for price change. This
           pressure is itself a function of the drug supply gap, a graphical function whose
                                 Chapter 3  Modelling Dynamic Systems 79

shape is sketched in the lower left of Figure 3.14. To understand the price
change formulation, first imagine the drug supply gap is zero – there is just
enough volume of drugs being supplied by dealers to satisfy demand. Under
this special condition the pressure for price change is logically zero and so too
is the change in street price itself. The multiplicative formulation ensures no
price change when the pressure for price change is zero. Now suppose there
is a shortage of drugs on the street. The drug supply gap is positive and,
through the graph, the pressure for price change is also positive. Moreover, as
the gap grows the pressure rises more quickly than a simple linear proportion.
The relationship is non-linear, with increasing gradient. A mirror image
applies when there is a surplus of drugs and the drug supply gap is negative.
Pressure for price change is expressed as a fraction per month, so the resulting
change in price is the street price itself multiplied by this fraction per month.
The units of price change are £/kilogram/month and an inspection of the price
change equation shows the required dimensional balance.

Notice that the price itself feeds back to influence price change. This is quite a
subtle dynamic formulation and has the curious, though realistic, implication
that there is no pre-determined market price or cost-plus anchor toward which
price adjusts. The only meaningful anchor is the current price. Hence, if there
is a chronic undersupply the price will relentlessly escalate, and conversely if
there is a chronic oversupply the price will steadily fall. Price settles at
whatever level it attains when supply and demand are balanced, no matter
how high or low.




Allocation of Police
The formulation for the allocation of police is shown in Figure 3.15. It is a
classic example of an asset stock adjustment process. At the heart of the
formulation is a stock accumulation of police officers guided by an operating
policy for adjusting the allocation of police. The first equation is a standard
stock accumulation in which the number of police allocated to drug busting
this month is equal to the number allocated last month plus the change in
allocation during the month. The second equation represents the policy for
redeploying police to drug busting. The change in allocation of police depends
on the gap between the indicated allocation of police and the current number
of police allocated to drug busting. If there is pressure on the police
department from the community to deal with crime then this gap will be
positive and measures how many more police officers are really needed.
However, officers are redeployed gradually with a sense of urgency captured
in the concept ‘time to move staff’. The greater this time constant, the slower
the rate of redeployment for any given shortfall of police officers.
80 Experiments with the Model of Drug-related Crime

            Number of Police {this month} = Number of Police {last month} + dt *           Change in {during month}
            Allocated to Drug               Allocated to Drug              month           Allocation
            Busting                         Busting                                        of Police
            police officers                 police officers                                police officers
                                                                                           per month

            Change in                  Indicated             Number of Police          Time to
            Allocation        =        Allocation            Allocated to Drug
            of Police                                  –                               Move Staff
                                       of Police             Busting                   months
            police officers            police officers       police officers
            per month

                                                                            Indicated Allocation
                                                                                  of Police
                                                                                police officers



                                  Time to Move
                                      Staff                                                   Number of Police
                                     months                                                   Allocated to Drug
                                                                                                   Busting
                                                                                                 police officers

                                                            Change in Allocation
                                                                   of Police
                                                           police officers per month
                              Figure 3.15 Formulation for the allocation of police


            The formulation divides the shortfall by the time to move staff, resulting in a
            dimensionally balanced equation with appropriate units of police officers per
            month.



            Experiments with the Model
            of Drug-related Crime
            A Tour of the Model
            Open the file called ‘Crime and Drugs’ in the learning support folder for
            Chapter 3. An overview diagram like Figure 3.16 appears showing the main
            sectors, stock accumulations and links.4


            4 The reinforcing feedback loop that drives growth in drug-related crime is not visible in the sec-

            torised diagram in Figure 3.16. The reason is that concepts which are the link pins between sectors
            are duplicated in each of the joined sectors. So, for example, drug seizures appear in the police
            department and again in the street market. Similarly, the street price appears in the street mar-
            ket and again in the drug users sector. Drug-related crime appears in the drug users sector and
            again in the community. Finally, the call for police action appears in the community and again in
            the police department. This duplication is achieved in the software by ‘ghosting’ a variable name.
            A special ghost icon is placed on top of a variable and, when selected, a copy of the variable’s
            icon appears which can be moved and placed at any point on the model page. When deposited, a
                                                             Chapter 3  Modelling Dynamic Systems 81

                                                                                        POLICE DEPARTMENT
                         COMMUNITY

                          Community Sensitivity to Crime
     Drug Related Crime
                                                                     Call for Police Action
                                                                                                          Indicated Allocation of Police
                                                                   Time to Move Staff

                                                                                                        Number of Police
                                                                                                    Allocated to Drug Busting
                            Call for Police Action Graph 4

                                                                                   Change in Allocation
                                                                                       of Police

                                                                                                               Police Effectiveness
                                                                                                                 in Drug Busting




                          DRUG USERS                                                Drug Seizures
                                                                                                                            Graph 1



                                                                                              STREET MARKET
                                  Drug Related Crime
      Average Yield
    per Crime Incident
                                                                                      Change in
                                                                                     Street Price
                                                                                                             Street Price

                                                                                                                         Drug Seizures

                                   Funds Required to                                                 Supply of Drugs
                                    Satisfy Addiction                Pressure for                      on Street
                                                                     Price Change



                                                                                                                               Graph 2
     Demand for Drugs                                                                   Drug Supply Gap
                                Street Price
                                                        Graph 3
                                                                      Demand for Drugs                        Total Supply of Drugs




Figure 3.16 Overview of the drug-related crime model showing sectors, stocks
and links


First let’s tour the model and note the starting conditions in this imaginary
world. To generate the correct starting conditions press the ‘Run’ button in the
lower centre of the screen. When the simulation is complete, press the other
button labelled ‘Reset to Time Zero’. Now move the cursor into the world of
the drug users, to the phrase ‘drug-related crime’. This is a good place to
begin. A little box pops up containing the number 200, meaning that, when
the simulation begins, drug addicts are already committing 200 crimes per
month. Move backwards in the causal chain. You will find that addicts
collectively need £200 000 per month to fund their addiction (from demand of


ghost-like manifestation of the variable appears with a dotted outline. This replica carries with it the
variable’s underlying algebraic formulation for use in the new location. Other system dynamics soft-
ware packages offer similar functionality under different names, such as clone. It is not essential to
use ghosting or cloning in a sectorised model. Active links can instead be drawn between variables
in different sectors. However, in large models the use of ghosting or cloning is to be recommended
as it greatly reduces visual complexity and the daunting sight of a spaghetti-like tangle of connec-
tions. Even in small models like drugs and crime there is merit in such clarity. Moreover (and this
is important) the absence of overt visual links between sectors is a reminder of the invisibility of
feedback loops that weave their way across organisational boundaries.
82 Experiments with the Model of Drug-related Crime
            500 kilograms per month at a street price of £400 per kilogram) and that each
            crime yields £1000 on average. Now visit the community and check the
            ‘sensitivity to crime’ and ‘call for police action’. Typically a crime leads to five
            complaints, so the call for police action takes a value of 1000 complaints per
            month (200 ∗ 5) received from the community.5

            Next, move to the police department to probe what’s happening there. Initially
            there are 10 police officers allocated to drug busting but, due to the volume of
            complaints, the indicated allocation (the number of officers really needed) is
            13.6 Police effectiveness in drug busting, a productivity measure, is
            10 kilograms per police officer per month. Hence, drug seizures start at
            100 kilograms per month (10 officers each seizing 10 kilograms monthly on
            average).

            Now step out of the police department and into the street market. The total
            supply of drugs brought to the neighbourhood is assumed to be 500 kilograms
            per month, but the supply that actually reaches the street is 400 kilograms per
            month due to the effect of seizures. Demand for drugs is 500 kilograms per
            month, so the drug supply gap is 100 kilograms per month. This initial
            shortage leads to pressure for price increase of one per cent per month. Our
            tour of initial conditions is complete.


            Escalating Crime – The Base Case
            Now we are ready to simulate. Press the ‘Run’ button and watch the stock
            accumulations for street price and the number of police allocated to drug
            busting. They start small and, as time goes by, they quickly escalate. Press the
            ‘Run’ button again and now watch the little dials. What you see, over 48


            5 Note of warning: the parameter values in this small pedagogical model have not been carefully

            calibrated and would likely benefit from more field research and logical thought. For example, the
            street price of drugs is crudely initialised at £400 per kilogram (kg) and the total supply of drugs on
            the street is set at 500 kg per month. In a real-world modelling project both these numbers should
            be set as accurately as possible based on experts’ judgements and/or published data in government
            reports or the press; and should then be double-checked with a dose of logical reasoning. Some
            numbers are easier to pin down than others and once set can help clarify the values of other related
            parameters in a kind of logical bootstrapping. For example, in the drug–crime model the average
            yield per crime incident can be estimated on common-sense grounds. Knowledge of that number
            may then, through a process of logical reasoning, shed more light on the street price of drugs in £
            per kg.
            6 The numerical value of the change in allocation of police officers is displayed as 0.833333. Obvi-

            ously some judgement is needed in interpreting this numbingly precise value. It means that, on
            average, at the start of the simulation, the re-allocation of police officers to drug busting increases
            by the equivalent of about 80% of a single full-time equivalent police officer per month. Modellers
            should beware of misleading precision in a simulator’s calculations and round the numbers to a
            precision consistent with the problem situation.
                                                                               Chapter 3  Modelling Dynamic Systems 83

simulated months, are the changes and knock-on consequences that unfold
when drug addicts commit crimes, disturb a community, and invoke a
response from police. There is a lot going on so it is a good idea to make
several runs and study the dials sector by sector. After 48 months (4 years) of
drug busting and escalating crime, conditions are much worse.

To investigate how much conditions have changed by the end of the
simulation, repeat the same tour of variables you began with. In the world of
the drug user, crime has risen to 446 incidents per month and is still growing
fast. In the police department, 30 police officers are allocated to drug busting
and seizures have reached 296 kilograms per month. Meanwhile, the supply of
drugs on the street has dwindled to 204 kilograms per month and the street
price has reached £893 per kilogram.

To explore the dynamics in more detail, open the graphs located in the lower
right of each sector. The time charts shown in Figure 3.17 will appear showing
how conditions unfold from the perspective of each stakeholder.

           1: Call for Police Action                                                                                1: Call for Police Action                           2: Drug Seizures
 1:             2400                                                                                          1:        2400
                                                                                                              2:         400


                                                                                                                                         The police department
                                                                                        1                                                                                                               1

                                                                    1                                                                                                            1
                                                                                                              1:        1200                              1                                                 2
 1:             1200                             1                                                            2:         200
                            1                                                                                                        1
                                                                                                                                                                                     2
                                                                                                                                                              2
                                                                                                                                         2
                                                          The community
                                                                                                              1:             0
 1:                 0                                                                                         2:             0
                        0                     12                 24                   36               48                        0                   12                      24                        36               48
Page 1                                                          Months                                       Page 1                                                        Months
                                                               Community                                                                                              Police Department 1




             1: Demand for Drugs           2: Funds Required to Satisfy Ad…    3: Drug Related Crime            1: Demand for Dr… 2: Supply of Drug… 3: Drug Supply Gap 4: Drug Seizures 5: Street Price
      1:          500    1                         1                   1                  1                    1:       500    1                  1                1                 1
      2:       500000                                                                                          2:
      3:          600                                                                                          3:      1000
                                                                                                               4:       400       2                 2
                                                                                                                       1000                                           2                             5
                                                                                                               5:
                                                                                                                                                                                         2
                                                                                             2                                           The street market                                         5
                                                                           2                                   1:                                                                                                   4
                                                                                                 3             2:            0                                               5
      1:          250
      2:       250000                                 2                                                        3:          500
      3:          350                                                                                          4:          200                       5
                                2                                              3                               5:          500                                                                 4
                                                                                                                                                                       4
                                                                                                                                                 4
                                                          3
                                       3                                                                                                                                                                        3
                                                     The world of the drug user                                1:
                                                                                                               2:
                                                                                                               3:
                                                                                                                          -500
                                                                                                                             0
                                                                                                                                             3                    3                        3
      1:             0
      2:             0                                                                                         4:            0
      3:           100                                                                                         5:            0
                            0                   12                  24                 36               48                       0                       12                    24                      36               48
 Page 1                                                                                                       Page 1                                                         Months
                                                                  Months
                                                              World of Drug User                                                                                           Street Market


                                                Figure 3.17 Dynamics as seen in each sector


Begin with the police department (Graph 1). The call for police action (line 1)
starts at 1000 complaints per month and grows steadily to more than 2000 after
48 months. More complaints lead to growth in drug seizures (line 2) from
84 Experiments with the Model of Drug-related Crime
            100 to almost 300 kilograms per month. The underlying re-allocation of police
            officers to drug busting is shown on a separate page of the graph, which can
            be viewed by selecting the ‘page’ tab in the bottom left of the chart. A new
            page appears (not included in Figure 3.17) that shows the indicated allocation
            of police (line 1) growing in response to complaints. Following the indicated
            allocation with a slight time lag, there is a corresponding increase in the
            number of police allocated to drug busting (line 2).

            Meanwhile, in the street market (Graph 2), demand for drugs (line 1) remains
            steady at 500 kilograms per month while drug seizures (line 4) grow.
            Therefore, the supply of drugs on the street falls (line 2) and the drug supply
            gap (line 3) rises. This shortage forces up the street price of drugs (line 5)
            from £400 to almost £900 per kilogram over four years. The result, in the
            world of the drug user (Graph 3), is a steady escalation of funds required (line
            2) that induces a corresponding increase in drug-related crime on a parallel
            trajectory (line 3). Meanwhile, demand for drugs (line 1) remains steady, at the
            same value already seen in the street market. Finally, from the community’s
            viewpoint (Graph 4), drug-related crime is rising (line 1), provoking more
            complaints and an ever greater call for police action (line 2).




            Drilling Down to the Equations
            Feedback structure gives rise to dynamic behaviour, and the most detailed
            expression of feedback structure is to be found at the level of algebraic
            equations. The equations of the drug-related crime model can be found by
            ‘drilling down’ below the diagram. Select the ‘equation’ tab on the left of the
            screen and a whole page of equations is revealed, which are reproduced in
            Figures 3.18 and 3.19. The formulations are identical to the ones presented
            earlier in the chapter and you are invited to browse them. Notice they are
            conveniently organised by sector, starting with stock accumulations, then
            algebraic converters and finally graphical converters. Moreover, there is a
            one-to-one correspondence between the equations and the diagram, making it
            easy to move back and forth between the visual representation and its
            algebraic equivalent. The equations are readable like sentences and replicate
            the full variable names used in the diagram. The intention is to create ‘friendly
            algebra’, easy to communicate and interpret. For example, in the police
            department, the change in the allocation of police is equal to the difference
            between the ‘indicated allocation of police’ and the ‘number of police
            allocated to drug busting’, divided by the ‘time to move staff’. This expression,
            though algebraic, is pretty much plain English, and normally modellers strive
            to achieve such transparency, both to clarify their own thinking and to
            communicate the algebra to others.
                                                  Chapter 3  Modelling Dynamic Systems 85

COMMUNITY
Call for Police Action = Drug Related Crime * Community Sensitivity to Crime {complaints per month}
Community Sensitivity to Crime = 5 {complaints per incident}


POLICE DEPARTMENT
Number of Police Allocated to Drug Busting(t) = Number of Police Allocated to Drug Busting(t-dt) +
(Change in Allocation of Police) * dt
INIT Number of Police Allocated to Drug Busting = 10 {police officers}
Change in Allocation of Police = (Indicated Allocation of Police - Number of Police Allocated to Drug Busting) /
Time to Move Staff {police officers per month}
Drug Seizures = Number of Police Allocated to Drug Busting *
Police Effectiveness in Drug Busting {kg per month}
Police Effectiveness in Drug Busting = 10+STEP(0,12) {kilograms per officer per month}
Time to Move Staff = 3 {months}
Indicated Allocation of Police = GRAPH(Call for Police Action)
(0.00, 10.0), (500, 10.0), (1000, 12.5), (1 500, 16.5), (2000, 26.5), (2 500, 47.5), (3000, 69.5), (3 500, 81.0), (4000,
88.0), (4500, 93.0), (5 000, 95.0)

            Figure 3.18 Equations for the Community and Police Department


STREET MARKET
Street Price (t) = Street Price (t-dt) + (Change in Street Price) * dt
INIT Street Price = 400 {£ per kg}
Change in Street Price = Street Price * Pressure for Price Change {£ per kg per month}
Total Supply of Drugs (t) = Total Supply of Drugs (t-dt)
INIT Total Supply of Drugs = 500 {kg per month}
Drug Supply Gap = Demand for Drugs – Supply of Drugs on Street {kg per month}
Supply of Drugs on Street = Total Supply of Drugs – Drug Seizures {kg per month}
Pressure for Price Change = GRAPH (Drug Supply Gap)
(–1 000, –0.203), (–800, –0.142), (–600, –0.0925), (–400, –0.0475), (–200, –0.02), (0.00, 0.00), (200, 0.02),
(400, 0.0525), (600, 0.105), (800, 0.153), (1000, 0.223)


WORLD OF THE DRUG USERS
Average Yield per Crime Incident = 1000 {£ per incident}
Demand for Drugs = 500 {kg per month}
Drug -related Crime = Funds Required to Satisfy Addiction / Average Yield per Crime Incident {incidents per month}
Funds Required to Satisfy Addiction = Demand for Drugs * Street Price {£ per month}

       Figure 3.19 Equations for the street market and world of the drug users


The same transparency applies to stock accumulations and even to non-linear
relations in graphical converters. For example, in the street market, the street
price of drugs at time t is equal to the street price at the previous time (t−dt)
plus the change in street price over the period dt (the interval of time between
t−dt and t). The change in street price is then expressed as the product of
‘street price’ and ‘pressure for price change’. In turn, the pressure for price
change is formulated as a non-linear graph function of the drug supply gap.
86 Experiments with the Model of Drug-related Crime
            The shape of this graph is specified by the paired numbers shown at the end
            of the equation, where the first number is the size of the drug supply gap (in
            kilograms per month) and the second number is the corresponding value of
            the pressure for price change (the fractional change per month). The actual
            shape can be seen by double selecting the model icon representing pressure
            for price change. A window appears containing a graph constructed from
            these numbers. The drug supply gap is on the horizontal axis and the pressure
            for price change is on the vertical axis.


            Anomalous Behaviour Over Time
            and Model Boundary
            A simulator is a relentless and unforgiving inference engine – it shows the
            logical implications of all the assumptions it contains; the behaviour over time
            that will unfold given the structure. This enforced consistency between
            assumptions and outcomes has the power to surprise people and is a major
            benefit of simulators for strategy development. Surprise behaviour often
            reveals flaws and blind spots in people’s thinking. Modellers themselves are
            the first beneficiaries of such ruthless consistency during the early diagnostic
            testing of a new model. The drug-related crime model provides a simple
            example.

            Recall the dynamic hypothesis behind the model. Escalating crime is
            attributable to police drug busting that removes drugs (and drug dealers) from
            the streets. A side effect is to push up the street price of drugs and this price
            inflation inadvertently forces addicts to commit more crime, leading to more
            drug busting and so on. The structure is a reinforcing loop and the simulator
            shows that crime escalation is possible given reasonable operating
            assumptions about the police department, street market, the community and
            addicts themselves.

            An extension of the simulation from 48 to 60 months pushes this logic beyond
            the limits of common sense and reveals a world in which the price of drugs is
            sky high, crime has increased six-fold and the supply of drugs on the street is
            negative! Figure 3.20 shows this anomalous scenario in more detail. To create
            these charts open the model called ‘Crime and Drugs – 60 months’7 and press
            the ‘Run’ button. Open Graph 1 in the police department. The call for police
            action (line 1) begins at 1000 complaints per month and escalates to more
            than 6000 after 60 months (five years). Notice the steep upward trajectory
            typical of exponential growth from a reinforcing feedback loop.


            7 This model is identical to the previous one but the length of the simulation has been increased to

            60 months by changing ‘run specs’ in the pull-down menu headed ‘Run’. In addition, the vertical
            scale of chart variables has been adjusted so the simulated trajectories do not go out of bounds.
                                                                            Chapter 3  Modelling Dynamic Systems 87

     1: Drug Related Crime                         2: Call for Police Action                                  1: Call for Police Action                        2: Drug Seizures
1:       1800                                                                                            1:       7200
2:       7200                                                                                            2:       1200


                                                                                                                                                   The police department
                                                   The community
1:        900                                                                                            1:       3600
2:       3600                                                                                            2:        600

                                                                                           2
                                                                                                                                                                                               1   2
                                                                        2          1                                                                                      1
                        2                      2                1                                                                                  1
                                       1                                                                                      1                        2                      2
                    1                                                                                                             2
            0                                                                                                         0
1:                                                                                                       1:           0
            0
2:                                                                                                       2:
Page 1          0                    15                       30                 45                 60   Page 1           0                       15                    30                    45                   60

                                                          Months                                                                                                      Months
                                                         Community                                                                                             Police Department 1
×



     1: Demand for Drugs        2: Funds Required to Satisfy Addiction          3: Drug Related Crime         1: Demand for Drugs     2: Supply of Drugs   3: Drug Supply Gap 4: Drug Seizures 5: Street Price
                                                                                                         1:       500         1                    1                      1                    1
1:     500          1                      1                        1                  1                 2:       500
2: 1500000                                                                                               3:      1000             2
3:                                                                                                       4:      1200                                  2
      1800                                                                                               5:      3000                                                         2
                                                                                                                                                                                                               5
                                                                                                                                                                                                   2
                                                                                                         1:       250
                                                                                                         2:         0
1:       250                        The world of the drug user                                           3:
                                                                                                         4:
                                                                                                                  500                                  The street market                               3
                                                                                                                                                                                                           4
2:    750000                                                                                                      600
                                                                                                         5:      1500
3:       900
                                                                                                                                                                                          5
                                                                                           2   3
                                                                                                         1:         0                                               5             3   4
                                                                                                                  500                         5            3
                                                                        2                                2:                           3   4                     4
                                               2                            3                            3:         0
                        2                           3                                                    4:         0
1:          0               3
2:          0                                                                                            5:         0
3:          0                                                                                            Page 1           0                   15                     30                   45                   60
Page 1          0                    15                       30                 45                 60                                                            Months
                                                                                                                                                               Street Market
                                                         Months
                                                    World of Drug User
×

                        Figure 3.20 Anomalous dynamics in a 60-month simulation


Meanwhile, drug seizures rise in a similar exponential pattern until month 55
when the rate of increase begins to moderate. The reason for this slowdown is
that police are being overstretched and it is increasingly difficult for
department leaders to re-allocate officers to drug busting, despite the rising
call for police action. Turn to page 2 of the police department chart to see the
overstretch effect in more detail. The indicated allocation of police (line 1)
rises exponentially to 70 police officers in month 54, as the police department
recognises the escalating call from the community for police action. However,
in the final six months of the simulation the department encounters its own
manpower limit to drug busting, since (by assumption) no more than 95
officers can be allocated to the task, no matter how great the call from the
community. The indicated allocation gradually levels out at 95 officers and the
growth in the actual number of police allocated to drug busting (line 2) begins
to slow down.

So far so good, in the sense that the trajectories are plausible from an
operational viewpoint. But the full consequences are quite surprising. The cap
on police effort does not stop crime escalation. To understand why step into
the ‘street market’ and open Graph 2. The demand for drugs (line 1) is steady
at 500 kilograms per month throughout the entire 60 months, reflecting the
88 Experiments with the Model of Drug-related Crime
            assumption that addicts will seek their daily fix regardless of supply.
            Meanwhile drug seizures (line 4) are rising. Between months 30 and 45 they
            increase from 160 to 244 kilograms per month. By month 54 seizures are
            500 kilograms per month – equal to the entire supply. So according to this
            scenario by month 54 there are no more drugs available on the street – they
            have all been seized. Moreover, by month 60, police officers are seizing more
            drugs than the dealers themselves can obtain and the supply of drugs on the
            street (line 2) is negative. Clearly this extreme situation is illogical – a fallacy in
            the model revealed by simulation. Common sense says police cannot seize
            more drugs than are supplied. There is one more subtle twist in this diagnostic
            simulation. The drug supply gap (line 3) fuels an exponential rise in street
            price (line 5), which shows no sign of slackening, despite the levelling-off of
            police effort at the end of the simulation.

            A modeller faced with these contradictions returns to the model’s assumptions
            to find the fallacy. A few possibilities come to mind. The simplest, and least
            disruptive to the integrity of the model, is that police effectiveness in drug
            busting is not constant (as assumed) but depends on the supply of drugs on
            the street. As supply is reduced through drug seizures it becomes more and
            more difficult for police to trace the few drugs that remain – an example of the
            ‘law of diminishing returns’. This formulation requires a new causal link and a
            graphical converter that shows police effectiveness as a non-linear function of
            the supply of drugs on the street.8 Such a re-formulation would solve the


            8 If you try to add this connection to the diagram an error message is generated saying ‘sorry, but

            that would create a circular connection’. The software is pointing out a new fallacy. In a dynamical
            system every feedback loop must contain at least one stock accumulation that stores the changes
            generated around the loop. In this case, the supply of drugs on the street could be reformulated as
            a stock accumulation:
                          Supply of drugs on the street (t) = supply of drugs on the street (t − dt)
                                                              + (change in street supply) ∗ dt
                          INIT supply of drugs on the street = 400 {kilograms per month}
            INFLOWS:
                  Change in street supply = (indicated supply of drugs on the street
                                             − supply of drugs on the street) / time to affect street supply
                  Indicated supply of drugs on the street = total supply of drugs − drug seizures
                  Time to affect street supply = 1 (month)
            To complete the new formulation simply add diminishing returns to police effectiveness:
             Drug seizures = number of police allocated to drug busting ∗ police effectiveness in drug busting
             Police effectiveness in drug busting = 10 ∗ GRAPH (supply of drugs on the street)
                                                    {kilograms per officer per month}
            Sketch your own graph, which should be non-linear on a scale between zero and one. When the
            supply of drugs on the street is high then police effectiveness should be at a maximum value of
            one. When the supply of drugs on the street is significantly reduced (say less than half its initial
            value) then police effectiveness begins to decline, and should reach zero when the supply on the
            street is zero.
                                 Chapter 3  Modelling Dynamic Systems 89

absurdity of negative supply, but would not necessarily deal with price
escalation (line 5). The problem here is that any sustained supply shortage,
even a 20% shortfall or less, will invoke an upward drift in price, because
there is no cost anchor for the price of drugs. Recall that the rate of change of
price is proportional to the current street price and the drug supply gap. Such
price behaviour is plausible in a market where demand is totally inelastic; yet
endless price escalation is clearly unrealistic. This inconsistency suggests the
need for a more radical change to the model – a rethink not only of individual
formulations but also an expansion of the model boundary. One idea is to
include the dynamics of supply. The current model assumes the total supply of
drugs is fixed, so drug seizures create a permanent shortage on the street.
However, if the street price is high then, sooner or later, the supply of drugs
will increase to compensate for drug busting, thereby re-establishing an
equilibrium of supply and demand.

Not surprisingly, the small pedagogical model of drugs and crime in this
chapter has its limitations. It illustrates principles of model building but would
not be an adequate model to address drugs policy. However, the same
modelling principles can and do lead to useful policy models in the context of
serious applications projects, exemplified in Homer’s (1993) study of national
cocaine prevalence in the USA.



Benefits of Model Building and Simulation
In this chapter we have seen what it takes to convert qualitative feedback
loops into a dynamical model and simulator complete with stock
accumulations, causal links, information flows and dimensionally balanced
algebraic equations. There is a lot of work involved and considerable skill
needed to develop robust formulations that mean the same algebraically as
you intend. But the pay-off from this extra effort is well worthwhile because
the result is far, far more than a diagram. It is a simulator: an inference engine
to diagnose performance problems; a virtual world to experience dynamic
complexity and stimulate imagination; and a laboratory to design and test new
policies and strategies.

There are other benefits, too, that come from the modelling process. There is
the discipline of combining operational detail with feedback systems thinking,
thereby ‘seeing the forest’ without losing sight of the trees. There is greater
clarity and precision about causality and interdependence in business and
society that stems from modelling explicit stock accumulation and
representing the information network that drives decision making and
coordinates action. There is the opportunity (particularly for models built with
90 References
          management teams) to develop shared vocabulary and concepts relevant to
          strategy. The focus on units of measure in equation formulation sharpens
          people’s thinking about the quantification of strategy and draws on their
          powerful collective mental database. A diagram of stocks, flows and feedback
          loops is an intermediate step to an algebraic model that helps communicate
          model assumptions and provides a framework for data collection. The diagram
          guides equation formulation and helps to ensure that the algebraic model
          remains consistent with people’s descriptions of how the parts of a complex
          organisation fit together.



          References
          Delauzun, F. and Mollona, E. (1999) Introducing system dynamics to BBC World
          Service: An insider perspective. Journal of the Operational Research Society, 50(4):
          364–371.

          Homer, J. (1993) A system dynamics model of national cocaine prevalence. System
          Dynamics Review, 9(1): 49–78.

          Sterman, J.D. (2000) Business Dynamics: Systems Thinking and Modelling for a
          Complex World. Boston, MA: Irwin McGraw Hill.

          Warren, K. (2002) Competitive Strategy Dynamics. Chichester: John Wiley & Sons.

          Warren, K. (2008) Strategic Management Dynamics. Chichester: John Wiley &
          Sons.

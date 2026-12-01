# sterman-business-dynamics-cap21

Fuente: pdf/sterman-business-dynamics-cap21.pdf (47 páginas). Texto extraído automáticamente.

---

21
Truth and Beauty:
Validation and Model Testing



            A model is a work offiction.
                                                              -Nancy Cartwright (1983, p. 153)

            William James used topreach the “willto believe. ’’ For my part, I should wish
            to preach the “will to doubt.” . . . What is wanted is not the will to believe, but
            the wish to find out, which is the exact opposite.
                                                  -Bertrand   Russell (1928/1961, pp. 104-106)’

            No I ain ’t got a witness and I can’t prove it
            But that’s my story and I’m stickin’to it.
                                                          -Lee Roy Parnell and Tony Haselden,
                                                         “That’s my Story,” sung by Collin Raye



       What makes a good model? As a modeler, how do you know the results can be
       trusted? As a model consumer, when should you accept a model as the basis for ac-
       tion? What questions should you ask, what evidence should be used, and what
       standards should be applied? Who decides? This chapter describes model testing
       and focuses on the process by which you and your clients can build confidence that
       a model is appropriate for the purpose. Unfortunately, testing is often designed
       to “prove” the model is “right,” an approach that makes learning difficult and


         ‘Sceptical Essays, 1928. 1961 edition, London: Unwin Books.

                                                                                                  845
846         Part VI   Model Testing


            ultimately erodes the utility of the model and the credibility of the modeler. Worse,
            many important tests are simply never done. Many modelers focus excessively on
            replication of historical data without regard to the appropriateness of underlying
            assumptions, robustness, and the sensitivity of results to assumptions about the
            model boundary and feedback structure. Modelers often fail to document their
            work, preventing others from replicating and extending it. Modelers and clients of-
            ten suffer from confirmation bias, selectively presenting data favorable to their pre-
            conceptions, and then stickin’ to their story despite the evidence. Model testing
            should instead be designed to uncover errors so you and your clients can under-
            stand the model’s limitations, improve it, and ultimately use the best available
            model to assist in important decisions. The chapter also describes specific tests and
            procedures you should follow to test the suitability of a model for your purpose,
            uncover flaws, and improve the chances your model will be used and useful. The
            tests can be applied by modelers and model consumers and range from examina-
            tion of model boundary assumptions to quantitative assessment of the model’s his-
            torical fit. Examples illustrate how the tests can be applied and how failure to do
            so often results in absurdity or project failure.



      VALIDATION AND VERIFICATION A RE lMPOSSlBLE
            Many modelers speak of model “validation” or claim to have “verified” a model.
            In fact, validation and verification of models is impossible. The word “verify” de-
            rives from the Latin verus-truth; Webster’s defines “verify” as “to establish the
            truth, accuracy, or reality of.” “Valid” is defined as “having a conclusion correctly
            derived from premises . . . Valid implies being supported by objective truth.”
                 By these definitions, no model can ever be verified or validated. Why? Be-
            cause all models are wrong. As described in chapter l , all models, mental or for-
            mal, are limited, simplified representations of the real world. They differ from
            reality in ways large and small, infinite in number. The only statements that can be
            validated-shown to be true-are pure analytic statements, propositions derived
            from the axioms of a closed logical system, because, as stated by the philosopher
            A. J. Ayer (1952, p. 3 l), “They do not make any assertion about the empirical
            world, but simply record our determination to use symbols in a certain fashion.”
                 Some modelers have long recognized the impossibility of validation in the
            sense of establishing truth. Forrester (1961, p. 123) wrote:
              Any “objective” model-validation procedure rests eventually at some lower level
              on a judgment or faith that either the procedure or its goals are acceptable without
              objective proof.
            Forrester’s view, controversial at the time, is now more widely shared among mod-
            elers. In an influential assessment of the state of policy modeling in the mid 1970s,
            Greenberger, Crenson, and Crissey (1976, p. 70-7 1) concluded that
              No model has ever been or ever will be thoroughly validated. . . “Useful,” “illumi-
              nating,” “convincing,” or “inspiring confidence” are more apt descriptors applying
              to models than “valid.”
Chapter 21 Truth and Beauty: Validation and Model Testing                                       a47


More recently, Oreskes, Shrader-Frechette, and Belitz (1994, p. 644) wrote, “Mod-
els are representations, useful for guiding further study but not susceptible to
proof.”
     The impossibility of validation and verification is not limited to computer
models. Any theory that refers to the world relies on imperfectly measured data,
abstractions, aggregations, and simplifications, whether the theory is embodied in
a large-scale computer model, consists of the simplest equations, or is entirely lit-
erary. The differences between analytic theories and computer simulations are dif-
ferences of degree only.
     Many argue that while the truth of a model cannot be established, surely its fal-
sity can. The late Sir Karl Popper’s philosophy of refutationism or falsificationism
remains popular among many scientists, modelers, and economists (e.g., Bell and
Senge 1980; Redman 1994; McCloskey 1994). While the truth of any empirical
statement can never be established, Popper famously argued that it is possible to
show a theory to be false. Empirical statements such as “all swans are white” can
never be verified. No matter how many swans we find to be white, we can never
be sure we’ve tested them all or that the next swan to hatch will be white. How-
ever, observation of a single black swan shows the statement to be false. Popper
argued that to be scientific a theory had to be subject to refutation, that is, it had to
be possible to falsify it by experiment or other empirical test. Once a theory is fal-
sified empirically it has to be discarded and replaced by some new, more accurate
theory. Only those theories that have not yet been refuted should be accepted and
that acceptance is always conditional.
     The widely taught story of Galileo’s experiment at the leaning tower of Pisa
provides a classic example. Galileo reportedly dropped cannonballs of different
weights from the tower, showing that they hit the ground at the same time. The old
theory that heavy objects fall faster than light ones was falsified and replaced with
the new theory that gravity causes all objects to accelerate earthward at a constant
rate, independent of m a s 2
     Popper called on scientists to seek the “crucial experiment” that, like Galileo’s,
could falsify their theories. If the proponents of a theory cannot describe an exper-
iment or evidence that would persuade them to abandon their theory, then, Popper
argued, it cannot be considered scientific, but must be recognized as a dogma no
different in principle from any matter of faith. He pointed to the claims of psycho-
analysis, Marxism, and astrology, among others, as prime offenders.
     This naive version of Popper’s approach enjoys continued popularity due to its
simplicity and intuitive appeal. There are indeed many cases where superstition
and ideology cloak themselves in the authority of science. Popper’s criterion of
falsifiability shows the emperors of these pseudosciences to be naked.
     Unfortunately, many people are taught the sound-bite version of refutationism
in introductory classes, never digging more deeply into the philosophy of science


   2Actually, Galileo measured the rate at which balls rolled down inclined planes (to slow their
acceleration and improve the accuracy of his measurements), and the story of the leaning tower
may be apocryphal. Simon Stevin of Bruges was likely the first to carry out the dropped-weight
experiment, publishing the results in 1587, prior to Galileo’s work (Boyer 1991).
848   Part VI Model Testing



      to discover its subtleties and limitation^.^ Most obviously, since all models are
      wrong, all can be falsified by some test or other. A rock falls faster than a feather,
      and even Galileo’s weights did not all fall to earth at exactly the same time-dense
      objects consistently fall faster than less dense ones, refuting the theory of constant
      acceleration. Since all models are false and refutable, which are we to use?
           Paradoxically, at the same time that all models are wrong, any particular theo-
      retical proposition can always be rescued from apparent falsification. Accurate
      measurement shows that objects of different masses and shapes do fall at different
      rates. Does this falsify the theory? No. As all grade school students are taught, ob-
      jects would fall at the same rate ifthere were no air friction. The theory is saved by
      invokmg an auxiliary hypothesis. During a 1971 Apollo 15 moonwalk, astronaut
      David Scott famously demonstrated the role of air friction by simultaneously drop-
      ping a hammer and a feather. Both fell to the surface at the same time. But suppose
      the feather hadn’t fallen as quickly as the hammer. Would physicists around the
      world have shouted, “The theory has been falsified!” and abandoned the idea that
      gravitational acceleration is independent of mass? Of course not. They would have
      invoked auxiliary hypotheses to explain the discrepancy. Perhaps static electricity
      in Scott’s glove slowed the feather’s descent. If static electricity were ruled out by
      subsequent tests, scientists would still not have rewritten the textbooks. Perhaps
      magnetite in the lunar surface accelerated the hammer’s fall. If this were ruled out,
      we would have postulated some other, unknown force. A favored hypothesis can
      always be saved by invoking other, auxiliary hypotheses.
           Tests of any theory take place at a particular time and place, with particular
      equipment and instruments. Experiments can never test the theory alone, but only
      the joint hypothesis consisting of the theory and the auxiliary assumptions that the
      equipment is properly set up, that the instruments work as expected, and that there
      are no sources of uncontrolled variation. No matter how carefully an experiment is
      done an infinite number of possible sources of uncontrolled variation always exist;
      therefore, there is always an infinite number of auxiliary hypotheses that can be in-
      voked to save any theory from disconfirmation. This realization, known as the
      Quine-Duhem thesis, means all theories can always be adjusted to accord with any
      data whatsoever without discarding the core propositions.
           The introduction of auxiliary hypotheses to save a favored theory is sometimes
      a rewarding path to knowledge. After the discovery of Uranus, observations re-
      vealed that its orbit did not follow the path predicted by Newton’s laws. Instead of
      discarding or modifying the inverse square law of gravitation, astronomers in-
      voked the auxiliary hypothesis that a more distant planet was perturbing its orbit.
      Assuming Newton was right, astronomers calculated where the new planet should
      be and Neptune was indeed found nearby in 1846. In this case, holding fast to
      Newton’s laws despite evidence contradicting the theory was a good strategy.
           Most often, however, auxiliary hypotheses serve to insulate a theory from
      confrontation with unfavorable data. Pre-Copernican astronomers reconciled


         3Lakatos (1976) provides a more sophisticated development of falsificationism.
Chapter 21 Truth and Beauty: Validation and Model Testing                                            849


discrepancies between the Ptolemaic system and observation by invoking ever
more complex epicycles. The epicycles preserved the favored hypothesis that the
earth reigned supreme at the center of the universe. Postulating yet another epicy-
cle could always eliminate any discrepancies revealed by more accurate observa-
tions. Copernicus, working with essentially the same evidence, abandoned the
geocentric theory and argued that the planets circled the sun. The evidence did not
determine the choice. Indeed, for a long time, the Ptolemaic system provided more
accurate predictions than the Copernican.
     Invoking auxiliary hypotheses to save a favored theory remains a central tac-
tic in battles between contending worldviews to this day. The most popular theory
of the big bang, known as inflation, initially required the total mass of the universe
to be much larger than observation suggested. Rather than abandon inflation in the
face of this apparent disconfirmation, physicists hypothesized that the universe
contains “missing matter” in the form of brown dwarves (unignited stars too dim
to see), WIMPS (weakly interacting massive particles undetectable by our instru-
ments), and even the presence of a “cosmological constant”-a mysterious force
hypothesized to push all matter apart. Only time will tell whether any of these aux-
iliary hypotheses will be supported by new data and become the new orthodoxy or
whether future physicists will look back on them as foolish errors. Physicists are
not alone in their mastery of the auxiliary hypothesis. In the face of laboratory
experiments and field data showing that people violate the axioms of rationality
and that markets are not perfectly efficient, some economists invoke auxiliary as-
sumptions, epicycles on epicycles, to preserve the core axioms of rationality and
equilibrium. Typical moves to save homo economicus from extinction include in-
vocation of information asymmetries, transaction costs, search and deliberation
costs, limitations on the repertoire of actions available to the agents, unusual util-
ity functions, and so on (see Simon 1984). Rationality and equilibrium are not em-
pirical facts but the central tenets of a deeply felt faith.4
     Theories built on such nonfalsifiable foundations constitute paradigms in the
sense of the late Thomas Kuhn (1970). Paradigms are self-consistent communities
of like-minded scientists, sharing a worldview encompassing not only a body of
theory and evidence but also methods of inquiry, standards of proof, textbook ex-
amples, and heroes. Kuhn argued that different paradigms are fundamentally in-
commensurable, meaning that rational choice between paradigms based on
evidence is not possible and does not drive changes in the dominant scientific the-
ories of an era.
     The real significance of Kuhn’s paradigms and the Quine-Duhem thesis is this:
The decision to abandon a theory is never forced upon us by reality but is always
and essentially a human choice. When theory and data clash, we necessarily



    4This discussion is not meant to single out economics. All serious scientific theories include
a core of favored beliefs that are not subject to refutation. Try to imagine an experiment or em-
pirical result that could persuade a system dynamics modeler that feedback loops don’t exist.
See Meadows (1980).
850   Part VI Model Testing


      choose between them using nonevidential criteria, such as parsimony, elegance, or
      conformance to religious, political, or aesthetic beliefs.
          Validation is also intrinsically social. The goal of modeling, and of scientific
      endeavor more generally, is to build shared understanding that provides in-
      sight into the world and helps solve important problems. Modeling is therefore
      inevitably a process of communication and persuasion among modelers, clients,
      and other affected parties. Each person ultimately judges the quality and appropri-
      ateness of any model using his or her own criteria. The physicist turned sociologist
      of science John Ziman notes, “The objective of Science . . . is a consensus of ra-
      tional opinion over the widest possible field” (1968, p. 9). C. West Churchman, a
      pioneer in the management sciences, goes further (1973, p. 12):
        A point of view, or a model, is realistic to the extent that it can be adequately inter-
        preted, understood, and accepted by other points of view.

      Recognizing the fundamentally subjective and social nature of model evaluation
      does not mean model testing is unscientific or that in practice any test or criterion
      is just as good as any other. Likewise, the Quine-Duhem thesis is not a justification
      for avoiding empirical tests, ignoring evidence, or stonewalling critics. For those
      who believe the US government covered up the alleged 1947 crash of an alien
      spacecraft in Roswell, New Mexico, any government denials are simply further ev-
      idence of the conspiracy. These believers are extremely creative in invoking auxil-
      iary hypotheses to interpret any information, no matter how negative, as consistent
      with the truth as they see it. Whether used in the service of a cult or a scientific the-
      ory, such behavior results in an internally consistent worldview sealed off from
      surprise and immune to evidence. Modelers should focus on tests that can reveal
      the limitations of our current models, mental and formal. Oreskes et al. (1994)
      write:
        We must admit that a model may confirm our biases and support incorrect intu-
        itions. Therefore, models are most useful when they are used to challenge existing
        formulations, rather than to validate or verify them. Any scientist who is asked to
        use a model to verify or validate a predetermined result should be suspicious.
      If validation is impossible and all models are wrong, why then do we bother to
      build them? As a leader you must recognize that you will be using a model-men-
      tal or formal-to make important decisions. Your choice is never whether to use a
      model but only which model to use. Your responsibility is to use the best model
      available for the purpose at hand despite its inevitable limitations. The decision to
      delay action in the vain quest for a perfect model is itself a decision, with its own
      set of consequences. Experienced modelers likewise recognize that the goal is to
      help their clients make better decisions, decisions informed by the best available
      model. Instead of seelung a single test of validity models either pass or fail, good
      modelers seek multiple points of contact between the model and reality by draw-
      ing on many sources of data and a wide range of tests. Instead of viewing valida-
      tion as a testing step after a model is completed, they recognize that theory
      building and theory testing are intimately intertwined in an iterative loop. Instead
      of presenting evidence that the model is valid, good modelers focus the client on
      the limitations of the model so it can be improved and so clients will not misuse it.
             Chapter 21 Truth and Beauty: Validation and Model Testing                        851



21.2    QUESTIONS MODEL USERS SHOULD ASK-
        Bu-r USUALLY DON’T
             In most debates over particular models philosophical considerations are like the
             official ideology an army fights for: great in principle but forgotten in the heat of
             battle. In practice, models fall on the field of organizational conflict for more
             mundane and avoidable reasons. Meadows and Robinson (1985) reviewed nine
             models designed to address various public policy questions in the areas of eco-
             nomic development, resources, and the environment. The models used methods in-
             cluding econometrics, linear programming, and inputloutput analysis, as well as
             system dynamics. Though the models were “identified as ‘better than average’ ” by
             the authors and by “other modelers, clients, and sponsors,” Meadows and Robin-
             son (p. 104) found “mismatches of methods with purposes, sloppy documentation,
             absurd assumptions buried in overcomplex structures, conclusions that do not even
             follow from model output, and project management strategies that destroy the pos-
             sibility of influencing actual policy.” The record in the world of business models is
             at least as dismal.
                  As an antidote, Table 21-1 lists a variety of questions modelers, and especially
             model users, should ask but usually don’t. These questions are designed to assess
             the overall suitability of the model to your purpose, its conformance to fundamen-
             tal formulation principles, the sensitivity of results to uncertainty in assumptions,
             and the integrity of the modeling process.

211.3   PRAGMATICS AND POLITICS OF MODEL USE
             Once we recognize that all models are wrong and abandon the black and white
             dualism of truth and falsification, we can focus on the important questions: Is the
             model useful? Do its shortcomings matter? To answer these questions you must
             first ask: Useful for what purpose? Matter to whom?
                  Model users must critically assess the model’s boundary, time horizon, and
             level of aggregation in light of their purpose. The model boundary determines
             which variables are treated endogenously, which are treated exogenously, and
             which are excluded altogether. Factors relevant to the purpose must be captured
             endogenously. Treating a concept as exogenous, or omitting it, cuts all feedbacks
             involving that variable. Models with narrow boundaries don’t capture the system’s
             responses to policies, leaving the clients to discover them as unforeseen side
             effects in the real world. Narrow model boundaries are the single greatest source
             of policy resistance in systems (chapter 1).
                  Section 21.4 discusses tests to help answer questions about model purpose and
             boundary, physical and decision-making structure, and sensitivity analysis. This
             section focuses on the practical and political issues of modeling. There are no
             value-free theories and no value-free models. Model users must ask about the mod-
             elers’ biases (and their own). How do these biases, especially those we were not
             aware of, color the assumptions, methods, and results?
                  The cost and effort required to run the model also affect the reliability of the
             results. Large models pose formidable data quality challenges. Simply ensuring
             that there are no typographical errors in a large model is a daunting task. If it is
852               Part VI Model Testing


TABLE 21-1
                   Purpose, Suitability, and Boundary
Questions model
                       What is the purpose of the model?
users should
ask-but                What is the boundary of the model? Are the issues important to the
                       purpose treated endogenously? What important variables and issues are
usually don’t          exogenous, or excluded? Are important variables excluded because there
                       are no numerical data to quantify them?
                       What is the time horizon relevant to the problem? Does the model include
                       the factors that may change significantly over the time horizon as
                       endogenous elements?
                       Is the level of aggregation consistent with the purpose?
                   Physical and Decision-Making Structure
                       Does the model conform to basic physical laws such as conservation of
                       matter? Are all equations dimensionally consistent without the use of
                       fudge factors?
                       Is the stock and flow structure explicit and consistent with the model
                       purpose?
                       Does the model represent disequilibrium dynamics or does it assume the
                       system is in or near equilibrium all the time?
                       Are appropriate time delays, constraints, and possible bottlenecks taken
                       into account?
                       Are people assumed to act rationally and to optimize their performance?
                       Does the model account for cognitive limitations, organizational realities,
                       noneconomic motives, and political factors?
                       Are the simulated decisions based on information the real decision
                       makers actually have? Does the model account for delays, distortions,
                       and noise in information flows?
                   Robustness and Sensitivity to Alternative Assumptions
                       Is the model robust in the face of extreme variations in input conditions or
                       policies?
                      Are the policy recommendations sensitive to plausible variations in
                       assumptions, including assumptions about parameters, aggregation, and
                       model boundary?
                   Pragmatics and Politics of Model Use
                       Is the model documented? Is the documentation publicly available? Can
                       you run the model on your own computer?
                       What types of data were used to develop and test the model (e.g.,
                       aggregate statistics collected by third parties, primary data sources,
                       observation and field-based qualitative data, archival materials,
                       interviews)?
                       How do the modelers describe the process they used to test and build
                       confidence in their model? Did critics and independent third parties review
                       the model?
                       Are the results of the model reproducible? Are the results “add-factored”
                       or otherwise fudged by the modeler?
                       How much does it cost to run the model? Does the budget permit
                       adequate sensitivity testing?
                       How long does it take to revise and update the model?
                       Is the model being operated by its designers or by third parties?
                      What are the biases, ideologies and political agendas of the modelers and
                       clients? How might these biases affect the results, both deliberately and
                       inadvertently?
Chapter 21 Truth and Beauty: Validation and Model Testing                        853


very expensive or time-consuming to run the model, it is a sure bet that adequate
sensitivity analysis has not been done, eroding the confidence you can have in the
reliability of the results. More insidious, when a model cannot be revised and run
quickly, the modelers tend to resist pressures to change it. Often, the modeler will
become defensive, arguing that suggested revisions or potential flaws are not im-
portant. The consequence of defensiveness is loss of client confidence that the
model can be useful, leading to implementation failure.
     You should also determine whether the model is being operated by its design-
ers or by third parties. The developers of models are often promoted or move into
other responsibilities, leaving their model to be maintained and run by others who
may not understand its assumptions or be able to modify it as conditions change.


21.3.1        Types of Data
Forrester (1980) identifies three types of data needed to develop the structure and
decision rules in models: numerical, written, and mental data. Numerical data are
the familiar time series and cross-sectional records in various databases. Written
data include records such as operating procedures, organizational charts, media re-
ports, emails, and any other archival materials. Mental data span all the informa-
tion in people’s mental models, including their impressions, stories they tell, their
understanding of the system and how decisions are actually made (as opposed to
what is written in procedures manuals), how exceptions are handled, etc. Mental
data cannot be accessed directly but must be elicited through interviews, observa-
tion, and other methods.
     The numerical data contain only a tiny fraction of the information in the writ-
ten database, which in turn is miniscule compared to the information available only
in people’s mental models. Most of what we know about the world is descriptive,
impressionistic, and has never been recorded. Such information is crucial for un-
derstanding and modeling complex systems. Imagine trying to manage a school,
factory, or city using only the available numerical data or even the written data.
Without the expertise of the participants, the result would be chaos.
     Those constructs for which quantitative metrics and numerical data are avail-
able are sometimes termed “hard data” or “hard variables.” “Soft variables,” in
contrast, are those for which numerical metrics and data are not available, includ-
ing factors such as goals, perceptions, and expectations. The term “hard” is in-
tended to show that numerical data are more accurate and real than qualitative data,
seen by many as insubstantial and unreliable. In reality, Disraeli was right: There
are “lies, damn lies, and statistics”-both hard and soft data can be biased, dis-
torted, and unreliable. Further, no numerical data are available for many of the
variables known to be critical to decision making. These might include customers’
perceptions of product quality, the level of trust between a manager and subordi-
nates, a purchasing manager’s belief about the reliability of a supplier, employee
morale, and investor optimism.
     Despite the critical importance of qualitative information some modelers re-
strict the constructs and variables in their models to those for which numerical data
are available and include only those parameters that can be estimated statistically.
These modelers defend the rejection of soft variables as being more scientific than
854   Part VI Model Testing


       “making up” the values of parameters and relationships. How, they ask, can the ac-
       curacy of estimates about soft variables be tested? How can statistical tests be per-
      formed without numerical data?
           Omitting structures or variables known to be important because numerical data
      are unavailable is actually less scientific and less accurate than using your best
      judgment to estimate their values. “To omit such variables is equivalent to saying
      they have zero effect-probably the only value that is known to be wrong!” (For-
      rester 1961, p. 57). Of course, you must evaluate the sensitivity of your results to
      the uncertainty in your assumptions-whether you estimated your parameters
      judgmentally or by statistical means.
           That said, it is important to use proper statistical methods to estimate parame-
      ters and assess the ability of the model to replicate historical data when numerical
      data are available. Many apparently soft variables such as customer perceptions of
      quality, employee morale, investor optimism, and political values are routinely
      quantified with tools such as content analysis, surveys, and focus groups. The
      quantification of soft variables often yields important insight into the dynamics of
      a ~ystem.~
           At the same time, the data you need to build and test your model are rarely
      available without significant cost and effort. Modelers must constantly make judg-
      ments about whether the time and cost of additional data gathering are justified. In
      the earliest phase of modeling it is often worthwhile to use experiential data and es-
      timate parameters judgmentally so you can get the initial model running as soon as
      possible. Sensitivity analysis of the initial model can then identify those parame-
      ters and relationships to which the behavior and policy recommendations are sen-
      sitive. Parameters that do not significantly affect the results need not be estimated
      with high accuracy, allowing you to focus your limited resources on those factors
      that do matter so they can be modeled and estimated more accurately.
           Some modelers go to the other extreme and discount the role of statistical pa-
      rameter estimation and numerical data in general. They argue that qualitative in-
      sights are more important than numerical precision and that model behavior is
      insensitive to variations in most parameter values. This is a serious error, even
      when the purpose of a model is insight and when behavior is insensitive to plausi-
      ble parameter values. Ignoring numerical data or failing to use statistical tools
      when appropriate is sloppy and lazy. It increases the chance that the insights you
      derive from your model will be wrong or harmful to the client. Rigorously defin-
      ing constructs, attempting to measure them, and using the most appropriate meth-
      ods to estimate their magnitudes are important antidotes to casual empiricism,
      muddled formulations, and the erroneous insights we often draw from our mental
      models. Forrester (1961, p. 59), while stressing the importance of experiential data,
      soft variables, and judgmental parameter estimates, cautions:
         These comments are not to discourage the proper use of the data that are available
         nor the making of measurements that are shown to be justified . . . Lord Kelvin’s



         50f course, there are subtle measurement issues in survey and related methodologies. Wording
      and question order can make large differences to responses, and, as observed in the case of the
      drug use surveys described in section 7.3, self-reports are often systematically biased.
Chapter 21    Truth and Beauty: Validation and Model Testing                                    855



     famed quotation, that we do not really understand until we can measure, still stands.
     But before we measure, we should name the quantity, select a scale of measure-
     ment, and in the interests of efficiency we should have a reason for wanting to
     know.

21.3.2          Documentation
Perhaps the most important pragmatic issue for modelers is documentation. Docu-
mentation is an integral part of the modeling process, at once one of the most im-
portant and most often neglected activities.
     Documentation is required to ensure that your results can be understood, repli-
cated, criticized, and extended by others. Without proper documentation, your
work is neither scientific nor useful.
     Most important, documentation is essential for you. Few things are more frus-
trating than trying to reconstruct the meaning of or rationale for your own model
because you didn’t take the time to document your work at the time. Document as
you build the model the first time. Don’t wait until you are finished with the “more
important” work of building the model-by then you may have forgotten why you
did what you did. Documenting as you go helps uncover errors that otherwise
might not be detected until much later, preventing costly rework. One of the sad-
dest sights I know is the look of panic on a thesis student’s face when, on the eve
of graduation, we discover an error in the model that early documentation would
have revealed. Table 21-2 presents guidelines for documentation. Follow them rig-
orously.

21.3.3          Replicability
Replication allows others to build on your work, provides an important check that
reveals errors, improves the transparency and utility of modeling work, and also
uncovers the occasional fraud.
     Unfortunately, replication is rarely done in the social and management sci-
ences.6 Hubbard and Vetter (1991, 1992) examined more than 2700 empirical
papers in economics and finance. They found only one pure replication. Only
about 4% of journal pages were devoted to replications with extensions of the orig-
inal work.
     The need for replication is great. In a pioneering study, Dewald, Thursby, and
Anderson (1986) worked with the Journal of Money, Credit and Banking to repli-
cate empirical studies received for consideration. Disturbingly, they found one-
third of the authors of previously published papers did not respond to repeated
requests to supply their data sets. Half the remainder chose not to submit their data
or could not locate them. Response rates were much higher for those whose papers


~~




   6There are many senses of the term “replication” including checking for errors, repeating an ex-
periment or study with exactly the same methods and data, repeating the study with similar experi-
mental conditions or with a new sample of data drawn from the same population, conducting a new
study aimed at testing the same hypotheses as the original, and others. For the nuances and different
views on replication, see the references cited above and also Collins (1991) and Cartwright (1991);
Wulwick (1996) provides a compelling example of the importance of replication.
856             Part VI   Model Testing


TABLE 21-2
                 Your results must be fully replicable.
Guidelines
for model            Ensure that independent third parties can replicate all your results using
documentation       only your written documentation.
                    Make your model and its documentation publicly available (for academic
                    research and public policy models). Create a website that allows anyone
                    to download and run your model.
                    Make your model available to all members of the client team (for business
                    models where there may be proprietary data). Include all those who will
                    be involved in or affected by implementation, even your critics.
                 Remember that you are writing for an audience.
                    Be sure that your documentation, simulation output, and text conform to
                    high standards for professional communication in the relevant field.
                    Describe the assumptions of the model: its structure, boundary, parameter
                    values, data sources, and overall rationale. Documentation is not merely a
                    printout of model equations.
                    Organize your documentation by model subsystem.
                    Present a structural diagram followed by an equation description for each
                    subsystem or key decision.
                    Present and describe your equations in a logical sequence, by
                    subsystem, so that readers do not have to refer to an alphabetical
                    equation listing.
                    Use descriptive names or phrases for variable names, not acronyms or
                    symbols. “Production Starts = Labor * Workweek * Productivity” is better
                    than “PS= L * W * P .
                    Include for each equation the full name of the variable (if it was
                    abbreviated), the units of measure, a description of the rationale and
                    function of the formulation, and the sources for any parameter values
                    or data.
                    Specify the units of measure for every variable and parameter, and make
                    sure all equations are dimensionally consistent.
                    Prepare a succession plan. Document the model so others can
                    understand, run, and modify it without having to ask you a lot of
                    questions. Recruit and train others who understand and can use the
                    model. Once you get promoted you won’t want to get email from your
                    successor asking how to use the model.




                were under consideration or just published. Among those who did respond,
                Dewald et al. found 69 instances of error in or inability to replicate results in 54
                data sets. They conclude, “Inadvertent errors in published empirical articles are a
                commonplace rather than a rare occurrence” and cautioned that “The frequency
                and magnitude of errors in empirical articles raise serious questions regarding the
                integrity of the refereeing process of professional journals.” In a follow-up article,
                Anderson and Dewald (1994) were disappointed to find that “A decade after the
                JMCB project, the replication of previous studies as a part of new research seems
                an infrequent occurrence.”
Chapter 21 Truth and Beauty: Validation and Model Testing                                      857


    Why is there so little replication? Replicating and extending someone else’s
study is viewed as uncreative drudge work by most researchers. Of those few repli-
cations that are attempted, journals are far more likely to publish those that contra-
dict the original findings, creating incentives for researchers to withhold their data
from others. Hubbard and Vetter (1991, 1992) found only 20% of the few repli-
cations and extensions in their sample provided full confirmation of the original
finding^.^
    Demanding that all models be fully documented and all results be fully replic-
able also defends against add-factoring-the practice of adding a fudge factor to
the output of a model so that it squares with the modeler’s intuition (Sterman
1988c; chap. 16). Add-factoring allows modelers to generate results they like while
avoiding the troublesome bother of actually using the model to reach conclusions
from well-documented assumptions.
     In one infamous study the Joint Economic Committee of the US Congress
(through the politically neutral General Accounting Office) asked the three leading
econometric forecasting firms to run their models under different assumptions
about monetary policy. Each firm supplied their forecasts and analysis of the dif-
ferent scenarios. In addition, the GAO repeated the simulations using the same
models, providing an independent replication test. In a scenario where the money
supply was held constant, one firm projected interest rates after a decade to be
7%/year. However, this apparently reasonable value was not the result of the
model. The GAO’s simulation of the same model yielded an interest rate of
34%/year, a result totally contrary to both economic theory and historical experi-
ence. What had happened? Faced with this ridiculous result, the model managers
at that firm had not bothered to correct the flaws in the model but simply add-
factored the interest rate down by the modest amount of 79%. The other models
fared little better (Joint Economic Committee 1982). The GAO’s replication test
revealed both the inability of the models to yield meaningful results and the ex-
tensive ad hoc adjustments made by the forecasters to cover up the flaws in their
models.
     Add-factoring is fraudulent and deceptive even when the modeler does not
keep it secret. Add-factoring allows unethical modelers to sell their mental models,
with all their ambiguity, hidden assumptions, and limitations, while at the same
time cloaking them in the authority of science. Add-factoring removes all con-
straints that might provide a check on the modelers’ biases and hubris. The late
Otto Eckstein, founder of the highly successful econometric forecasting firm Data
Resources, Inc., who coined the term “add factor,” admitted in a 1983 interview
that DRI’s forecasts were 60% model and 40% judgment. He conceded that his
forecasts sometimes reflected an optimistic view, modestly commenting that “Data
Resources is the most influential forecasting firm in the country . . . If it were in the
hands of a doom-and-gloomer, it would be bad for the country” (The Wall Street
Journal, 17 February 1983).



   7The low incidence of replication and high rate of nonreplicability are not unique to economics.
Indeed, these researchers and journals should be commended for their willingness to undertake and
publish studies highlighting the problem.
858                  Part VI Model Testing


                          Despite the continuing need, replication remains rare in the social sciences.
                     The situation in public policy debates and corporate modeling, where feedback
                     from peer review and refereeing are often absent and where models are kept secret
                     to protect their proprietary content, is far worse. The lack of replication and qual-
                     ity control undercuts the effectiveness of all modeling. You should not accept any
                     result generated by a model you can’t replicate.

                     21.3.4        Protective versus Reflective Modeling
                     Table 21-3 summarizes two polar approaches to model testing and the modeling
                     process. Modelers can use their models in a protective fashion, covering up im-
                     portant assumptions, using data selectively to support their prejudices, and acting
                     like an oracle. The protective mode of modeling is self-defeating. It seals the mod-
                     eler off from learning, weakening the model and reducing the chances of discover-
                     ing errors. It undercuts the credibility of the model and modelers, ultimately
                     destroying the possibility of successful implementation. Alternatively, modelers
                     can use their modeling in a reflective mode in which testing is designed to uncover
                     flaws and hidden assumptions, challenge preconceptions, and expose assumptions
                     for critique and improvement. Paradoxically, a reflective testing process designed
                     to uncover errors helps build confidence in the model and ultimately increases the
                     chances for sustained success.

21.4       MODEL TESTING IN PRACTICE
                     System dynamics modelers have developed a wide variety of specific tests to un-
                     cover flaws and improve models (e.g., Forrester 1973; Forrester and Senge 1980;
                     Barlas 1989, 1990, 1996). These tests help you answer the big-picture questions
                     discussed above and summarized in Table 21-1. Table 21-4 summarizes the main
                     tests, the purpose of each, and the principal tools and methods used in each.




TABLE 21-3
Protective and
                      Protective: Models used to                    Reflective: Models used to
reflective uses of    Prove a point                                 Promote inquiry
models                Keep assumptions hidden                       Expose hidden assumptions
                      Use data selectively                          Motivate widest range of empirical tests
                      Support preconceptions and                    Challenge preconceptions and
                          buttress preselected answers                  support multiple viewpoints
                      . . . and cover up the preselection           . . . and involve the widest community
                      Promote the authority of the                  Promote the empowerment of the
                          modeler                                       clients

                     Source:Adapted and revised from lsaacs and Senge (1992, p. 191).
                    Chapter 21 Truth and Beauty: Validation and Model Testing                         859



TABLE 21-4 Tests for assessment of dynamic models

 Test             Purpose of Test                         Tools and Procedures
                  ____


 1. Boundary      Are the important concepts for          Use model boundary charts, subsystem
    Adequacy      addressing the problem                  diagrams, causal diagrams, stock and flow
                  endogenous to the model?                maps, and direct inspection of model
                  Does the behavior of the model          equations.
                  change significantly when               Use interviews, workshops to solicit expert
                  boundary assumptions are                opinion, archival materials, review of
                  relaxed?                                literature, direct inspection/participation in
                  Do the policy recommendations           system processes, etc.
                  change when the model boundary          Modify model to include plausible additional
                  is extended?                            structure; make constants and exogenous
                                                          variables endogenous, then repeat sensitivity
                                                          and policy analysis.
 2,.Structure     Is the model structure consistent       Use policy structure diagrams, causal
    Assessment    with relevant descriptive               diagrams, stock and flow maps and direct
                  knowledge of the system?                inspection of model equations.
                  Is the level of aggregation             Use interviews, workshops to solicit expert
                  appropriate?                            opinion, archival materials, direct inspection
                  Does the model conform to basic         or participation in system processes, as in
                  physical laws such as                   (1) above.
                  conservation laws?                      Conduct partial model tests of the intended
                  Do the decision rules capture the       rationality of decision rules.
                  behavior of the actors in the           Conduct laboratory experiments to elicit
                  system?                                 mental models and decision rules of system
                                                          participants.
                                                          Develop disaggregate submodels and
                                                          compare behavior to aggregate formulations.
                                                           Disaggregate suspect structures, then repeat
                                                          sensitivity and policy analysis.
 3. Dimensional   Is each equation dimensionally           Use dimensional analysis software.
    Consistency   consistent without the use of            Inspect model equations for suspect
                  parameters having no real world         parameters.
                  meaning?
 4. Parameter     Are the parameter values                 Use statistical methods to estimate
   Assessment     consistent with relevant                 parameters (wide range of methods
                  descriptive and numerical                available).
                  knowledge of the system?                 Use partial model tests to calibrate
                  Do all parameters have real world        subsystems.
                  counterparts?                            Use judgmental methods based on
                                                           interviews, expert opinion, focus groups,
                                                           archival materials, direct experience, etc.
                                                           (as above)
                                                           Develop disaggregate submodels to estimate
                                                           relationships for use in more aggregate
                                                           models.
                                                                                              (Continued)
860                    Part VI Model Testing


TABLE 21-4       (Continued)

 Test               Purpose of Test                     Tools and Procedures
  5. Extreme        Does each equation make sense        Inspect each equation.
     Conditions     even when its inputs take on        Test response to extreme values of each
                    extreme values?                     input, alone and in combination.
                    Does the model respond plausibly    Subject model to large shocks and extreme
                    when subjected to extreme           conditions. Implement tests that examine
                    policies, shocks, and parameters?   conformance to basic physical laws (e.g.,
                                                        no inventory, no shipments; no labor, no
                                                        production).
  6. Integration  Are the results sensitive to the      Cut the time step in half and test for changes
     Error        choice of time step or numerical      in behavior. Use different integration methods
                  integration method?                   and test for changes in behavior.
  7. Behavior     Does the model reproduce the          Compute statistical measures of
     Reproduction behavior of interest in the system    correspondence between model and data:
                  (qualitatively and quantitatively)?   descriptive statistics (e.g., R2, MAE); time
                  Does it endogenously generate         domain methods (e.g., autocorrelation
                  the symptoms of difficulty            functions); frequency domain methods (e.g.,
                  motivating the study?                 spectral analysis); many others.
                  Does the model generate the           Compare model output and data qualitatively,
                  various modes of behavior             including modes of behavior, shape of
                  observed in the real system?          variables, asymmetries, relative amplitudes
                  Do the frequencies and phase          and phasing, unusual events.
                  relationships among the variables     Examine response of model to test inputs,
                  match the data?                       shocks, and noise.
  8. Behavior     Do anomalous behaviors result         Zero out key effects (loop knockout analysis).
     Anomaly     when assumptions of the model          Replace equilibrium assumptions with
                  are changed or deleted?               disequilibrium structures.
  9. Family         Can the model generate the          Calibrate the model to the widest possible
     Member         behavior observed in other          range of related systems.
                    instances of the same system?
 IO. Surprise       Does the model generate             Keep accurate, complete, and dated records
      Behavior      previously unobserved or            of model simulations. Use model to simulate
                    unrecognized behavior?              likely future behavior of system.
                    Does the model successfully         Resolve all discrepancies between model
                    anticipate the response of the      behavior and your understanding of the real
                    system to novel conditions?         system.
                                                        Document participant and client mental
                                                        models prior to the start of the modeling
                                                        effort.
                                                                                           (Continued)
                        Chapter 21 Truth and Beauty: Validation and Model Testing                          861




 Test                Purpose of Test                            Tools and Procedures
 I 1. SensitivityNumerical sensitivity: Do the                   Perform univariate and multivariate
      Analysis   numerical values change                         sensitivity analysis.
                 significantly. . .                              Use analytic methods (linearization, local
                 Behavioral sensitivity: Do the                  and global stability analysis, etc.).
                 modes of behavior generated by                  Conduct model boundary and aggregation
                 the model change significantly . . .            tests listed in (1) and (2) above.
                 Policy sensitivity: Do the                      Use optimization methods to find the best
                 policy implications change                      parameters and policies.
                 significantly. . .                              Use optimization methods to find parameter
                 . . . when assumptions about                    combinations that generate implausible
                 parameters, boundary, and                       results or reverse policy outcomes.
                 aggregation are varied over the
                 plausible range of uncertainty?
 12. System      Did the modeling process help                   Design instruments in advance to assess
     Improvement change the system for the better?               the impact of the modeling process on
                                                                 mental models, behavior, and outcomes.
                                                                 Design controlled experiments with
                                                                 treatment and control groups, random
                                                                 assignment, pre-intervention and post-
                                                                 intervention assessment, etc.
Source: Adapted and extended from Forrester and Senge (1980).



                         21.4.1        Boundary Adequacy Tests
                         Boundary adequacy tests assess the appropriateness of the model boundary for the
                         purpose at hand. The first step is to determine what the boundary is. Helpful tools
                         for this purpose include model boundary charts and subsystem diagrams (chapter
                         3). If the modeler does not supply these you should construct your own by direct
                         inspection of the model equations. Search the model equations for exogenous in-
                         puts to confirm that the list of exogenous variables is complete. Remember that all
                         constants are exogenous but may in fact be variable over the time horizon of inter-
                         est. You should inspect model diagrams, if provided, or construct causal diagrams
                         from the model equations to identify constants that might properly be considered
                         variable.
                              Once the model boundary is established, consider whether there are potentially
                         important feedbacks omitted from the model. Of course the list of omitted concepts
                         and variables is infinite. Your concern is whether any feedbacks omitted from the
                         model, if included, might be important given the purpose of the model. Interviews
862   Part VI Model Testing


      with key participants and outside experts, review of the relevant literature and
      archival materials, and direct experience with the system may suggest some
      processes that perhaps should be made endogenous. Construct a dynamic hypoth-
      esis suggesting how the inclusion of the candidate feedback might alter the dy-
      namics or policy implications of the model. If review of the data suggests the new
      structure might matter, you should add it to the model and examine its effects on
      the behavior (not only for the base case but also for a wide range of sensitivity
      tests).
           If an additional structure has a significant impact on the behavior or policy im-
      plications of the model then it must be included. If it has no impact, you can
      choose to omit it so your model is smaller and easier to explain or retain it if it
      builds client confidence in the model.

      Example: Model Boundary Assumptions in the Debate over NAFTA
      During the congressional debate over the North American Free Trade Agreement
      (NAFTA) in the early 1990s, proponents of NAFTA argued that free trade would
      boost the incomes and standard of living of all trading partners. The traditional
      economic theory of comparative advantage suggests trade benefits both parties be-
      cause each can produce more of what it is best at and trade for the rest, instead of
      producing all the goods and services it consumes with lower efficiency. NAFTA
      opponents, however, argued that companies would divert capital investment from
      the US, with its high wages and comparatively strict environmental regulations, to
      Mexico, destroying US jobs and harming the environment. They argued that capi-
      tal mobility would lead to a “race to the bottom” that would drag down wages,
      safety standards, and environmental quality as different countries competed for
      factories and jobs.
          Dozens of econometric models were used to predict the effects of NAFTA on
      the health of the US, Canadian, and Mexican economies and their results were
      used to buttress the arguments in the debate. The vast majority of these models
      suggested NAFTA would be a boon to all three economies, with little or no short-
      run costs. The models were used to argue that concerns over capital flight from the
      US were misplaced.
          The Congressional Budget Office (1993) examined 19 models used to make
      forecasts of the impact of NAFTA. Of the 19 models, 14 did not consider invest-
      ment flows at all. Of the five that did, four assumed there would be no impact on
      US investment. Implicitly, they assumed all NAFTA-induced investment in Mex-
      ico would come from nations other than the US. The one study that treated invest-
      ment endogenously concluded that NAFTA would transfer $2.5 billion per year in
      investment from US to Mexico, resulting in a loss of about 375,000 US jobs over
      5 years.
          Following standard practice since the days of Smith and Ricardo, most
      NAFTA modelers assumed that capital and labor were fixed and immobile. Goods
      flowed between nations in trade but capital and labor could not. The theory of
      comparative advantage works under these conditions. But when capital is mobile,
      comparative advantage no longer operates because businesses will locate in the re-
      gion with the greatest absolute advantage. Assuming immobile capital eliminated
Chapter 21 Truth and Beauty: Validation and Model Testing                         863


important feedbacks from the model boundary, feedbacks that changed the out-
come of the policy analysis.
    This discussion is not to argue that NAFTA was a mistake. Rather, the point is
that the results of the models depended on boundary assumptions that were at the
very least questionable and that were certainly not made explicit by the modelers.
None of the models endogenously treated NAFTA's effect on illegal and legal im-
migration, the effects of border development on environmental quality, water de-
mand, demographic patterns, and so on. Partisans (on both sides) selected models
consistent with their political views and did not make their assumptions available
for review. In the debate over NAFTA, as so often in public policy, models were
not used honestly as tools of inquiry to build shared understanding but as clubs to
beat down the other side.

21.4.2        Structure Assessment Tests
Structure assessment tests ask whether the model is consistent with knowledge of
the real system relevant to the purpose. Structure assessment focuses on the level
of aggregation, the conformance of the model to basic physical realities such as
conservation laws, and the realism of the decision rules for the agents.
     In both boundary adequacy and structure assessment testing, you should look
for free lunches, inconsistencies, and inappropriate assumptions about the avail-
ability, flexibility, and cost of the resources needed for activity to occur. Identify
externalities and side effects that should be captured endogenously. Make sure the
full costs and benefits of actions are captured. If necessary, create new model struc-
ture to account for these costs, even if the accounting systems in the real system do
not (see, e.g., the discussion of the costs of instability in chapter 19).
     Violations of physical laws such as conservation of matter or energy usually
arise because the model does not appropriately capture the stock and flow structure
of the system. Other common violations of physical law involve stocks that can
become negative. Real quantities such as inventories, populations, and cash bal-
ances cannot be negative. Therefore the outflows from all such stocks must ap-
proach zero as the stock approaches zero. This means there must be a first-order
negative feedback loop that restricts all the outflows from real stocks so that the
flow is zero when the stock is zero (section 13.3). These loops must be first-order
because any time delay in the loop could cause the rate to continue even after the
stock reaches zero, a physical impossibility. You can check for the presence of
first-order control by direct inspection of the equations.
     Free lunches arise when activities that require important resources in the real
system are assumed to occur without those resources in the model. For example,
the first supply chain model in chapter 18 assumed production starts equaled the
desired production start rate, implying the firm could adjust starts to the desired
rate instantly and without cost. Relaxing this assumption significantly alters the
dynamics of a supply chain.
     Structure assessment tests are carried out using many of the same tools useful
in boundary assessment. Subsystem diagrams and stock and flow maps help reveal
the level of aggregation. Policy structure and causal diagrams reveal the informa-
tion cues used in each decision. Direct inspection of the equations reveals the
864   Part VI   Model Testing


      heuristics assumed at each decision point. Partial model tests (chapter 15) can
      demonstrate the intended rationality of the individual decision rules. In addition,
      laboratory experiments can reveal how people actually make decisions in situa-
      tions analogous to those represented in the model (e.g., Sterman 1989a, b). Another
      technique to test the appropriateness of aggregation assumptions is to develop a
      more detailed submodel, then compare its behavior to that of the more aggregate
      formulation. As in boundary adequacy tests, disaggregation of a suspect structure
      may show that the extra detail is important. When disaggregation does not signifi-
      cantly affect model results and policy implications (relative to the purpose, as al-
      ways) then the original, simpler model can be retained.

      Example: Water Flowing Uphill
      The Pecos river originates in New Mexico and also flows through Texas. Begin-
      ning in the 1940s both states claimed its water. The dispute led to a series of law-
      suits over water rights. Engineering and hydrologic studies of the watershed dating
      as far back as 1949 were used by both states to plead their case with various courts.
           As described by Allison et al. (1994, p. 21), a review in the 1980s revealed that
      the model used by New Mexico “violated basic physical flow relations . . . For
      some reaches of the river. . . water would have had to flow upstream to satisfy the
      hydrological mass balance requirements.” The model developers failed to conduct
      basic tests for conformance to physical laws. Even more remarkably, the error went
      undetected for years despite the scrutiny applied to expert testimony in an adver-
      sarial proceeding. Once the error was discovered it formed a key part of the case
      for Texas. The US Supreme Court ultimately ruled in favor of the Lone Star state.

      Example: Reversing irreversible Decisions
      A linear programming model of the leather market consistently outperformed the
      actual market. Examining why the model did so much better than real people, the
      developers discovered that the model made exceptionally good use of its equations
      describing the supply of leather. During periods of economic downturn, the model
      simply converted the leather back into cows.*

      Example: Negative Stocks
      Andersen and Sturis (1988) proposed a model of a manufacturing firm to explore
      chaotic dynamics in a management setting. The model included the following
      structure for the shipment rate:
        Inventory = INTEGRAL(Producti0n Rate - Shipment Rate, Inventoryb)                  (21-1)
        Shipment Rate = Customers * Average Sales per Customer                             (21-2)
      where Average Sales per Customer was constant. The stock of customers was in-
      creased by recruitment resulting from sales effort and decreased as customers de-
      fected to other suppliers.
        Customers = INTEGRAL(Customer Recruitment - Customer Defection, Customersh)
                                                                           (21-3)

        8Source: Prof. Marshall van Alstyne, University of Michigan, personal communication.
Chapter 21 Truth and Beauty: Validation and Model Testing                                         865


The customer loss rate increased dramatically whenever inventory fell below the
desired level, as customers responded to low product availability:
                          Customers
               = (Normal Customer Life
                                             1   * Effect of Availability
                                                       on Defection
                                                                                            (21-4)

                                  Desired Inventory - Inventory
   Effect of Availability -
       on Defection
                          -
                                 (      Desired Inventory
                                                                                            (21-5)

Inspection of the equations shows the model lacks first-order negative feedback
control over the shipment rate (setting inventory to zero does not immediately
force shipments to zero). Though zero inventory does cause the stock of customers
to fall rapidly, the drop is not instantaneous, allowing inventory to fall below zero.
Imagine the case where a fire destroys all inventory one night. The next morning,
there has not yet been any change in the stock of customers, so shipments continue
though there is no product to ship. Reformulating the model to correct this and
other flaws significantly changes its dynamics and stability.

Example: Recovery of the US Economy from Nuclear War
During the Cold War the US government commissioned studies to assess the eco-
nomic impact of nuclear war. One such model, dubbed the “Economic Recovery
Model” (Dresch and Baum 1973) was used to evaluate the effects of different So-
viet attacks on the US, including a 500 megaton attack. To put that in perspective,
the bomb that destroyed Hiroshima yielded 14 kilotons, 36,000 times less. The
model suggested that the gross national product (GNP) of the US would recover to
80% of preattack production after just 9 years-and that’s total GNP, not GNP per
capita. They also examined the effects of an attack directed at the petroleum sec-
tor. Officials feared that a few missiles, by destroying the petroleum sector and
causing massive fuel shortages, might cripple the entire e c ~ n o m yThe
                                                                      . ~ model sug-
gested there was nothing to worry about. Immediately after a 250-megaton attack
directed at the petroleum sector, total GNP fell to 22% of the preattack rate. But
after 1 year, GNP jumped to 61% of prior output, and after 5 years it reached 94%
of preattack output.
     The amazing recovery potential suggested by these results means both the US
and USSR needed very large arsenals of nuclear weapons to ensure that they could
“win” a nuclear war and thus serve as a deterrent. Results such as these were cited
by cold warriors as evidence that the US needed still more nuclear weapons.
     Sastry, Romm and Tsipis (1987) conducted boundary and structure assessment
tests on the model and found a number of unreasonable assumptions. Though os-
tensibly dynamic, it was actually a general equilibrium input/output model in
which the entire economy was assumed to be in equilibrium at all times. The
model did not represent stocks of materials, energy, and other resources as dy-
namic quantities that could affect the ability of industries to function. In equilib-
rium, stocks are constant, so they are usually omitted from general equilibrium and
I/O models, which treat only the steady state flows of goods and services through

   9Destroying the petroleum industry requires targeting oil fields, ports, and refineries (nearly the
entire east, west, and Gulf coasts of the US, plus Texas, Oklahoma, Alaska, Ohio, and other states
where oil fields and refineries are located), causing a regrettable number of civilian casualties.
866   Part VI Model Testing


      the economy. Whether equilibrium is a reasonable assumption for the economy
      under normal circumstances can be debated. But the notion that the economy im-
      mediately returns to equilibrium after a nuclear war, without any shortages of ma-
      terials, energy, labor, and other resources upon which production depends, beggars
      belief.
           Dresch and Baum (1973), noting the flaws in their own model, commented
      that the near trebling of GNP in a single year “is largely a consequence of the two-
      year lag assumed to be required for capital replacement.” In their model capital
      stocks always reached optimal levels in 2 years independent of the capacity of the
      capital-producing industries, their ability to acquire the necessary raw materials
      and energy, the availability of liquid fuels to operate construction equipment and
      ship product to customers, the availability of skilled workers, and the ability of the
      government to maintain order-in short, without regard to the effects of the very
      attack their model was designed to evaluate.
           Sastry et al. (1987) modified a system dynamics model developed for the Fed-
      eral Emergency Management Agency to eliminate these free lunches and equilib-
      rium assumptions. In the revised model, small attacks focused on petroleum
      refineries could cripple the economy through a cascading chain of fuel shortages
      that shut down production of key industries such as transportation, construction,
      and manufacturing, thwarting efforts to rebuild the energy sector and causing food
      shortages that led to starvation and anarchy. The results implied that a very small
      strategic arsenal provided sufficient deterrent capability and that the strategic mis-
      sile defense system (so-called star wars) then advocated by the Reagan adminis-
      tration would have to be nearly perfect to protect the US.

      21.4.3       Dimensional Consistency
      Dimensional consistency is one of the most basic tests and should be among the
      very first you do. You should always specify the units of measure for each variable
      as you build your models. Do not wait until afterward to fill in the units and check
      for consistency. Dimensional inconsistency may reveal nothing more than a typo-
      graphical error, an inverted ratio, or a missing time constant. More often, units
      errors reveal important flaws in your understanding of the structure or decision
      process you are trying to model.
           Some simulation software packages for system dynamics now include auto-
      mated dimensional analysis so you can test for dimensional errors with a single
      command. However, a model that generates no error messages when you run the
      dimensional consistency check does not necessarily pass the test. Every equation
      must be dimensionally consistent without the inclusion of arbitrary scaling factors
      that have no real world meaning. The only way you can identify such fudge fac-
      tors is by direct inspection of the equations. Parameters with meaningless names,
      strange combinations of units (widgets2/$/month3), or nondimensionless parame-
      ters with values of unity are suspect.

      21.4.4       Parameter Assessment
      Before deciding how a parameter should be estimated or whether its value is rea-
      sonable make sure every constant (and variable) has a clear, real-life meaning.
Chapter 21   Truth and Beauty: Validation and Model Testing


Next you must decide how to estimate the values of each parameter. The basic
choice is formal statistical estimation from numerical data, or judgmental estimation.
     The estimation of parameter values from numerical data receives a great deal
of attention in modeling, particularly the econometric tradition. System dynamics
modelers are well advised to study econometrics and other approaches to formal
parameter estimation. It is essential to know how the important regression tech-
niques work, what their maintained hypotheses and limitations are, and when each
tool is appropriate. The maintained hypotheses are the assumptions about the data
and model that must hold for the estimation technique to give reliable and accurate
results. The most common method, multiple regression by ordinary least squares
(OLS), is often not appropriate in dynamic models. OLS estimates are not accurate
in the presence of collinearity (where the variables on the right-hand side are mu-
tually correlated), autocorrelation (where the dependent variable depends on its
own past values, that is, where there is feedback), and heteroscedasticity (where
the variance of the variables is not constant throughout the sample). Other, more
robust estimation methods are available, ranging from relatively simple maximum
likelihood and GLS (generalized least squares) methods to sophisticated methods
such as Kalman filtering. Each has its strengths and weaknesses; you should know
how to select the simplest method that is appropriate to the feedback structure of
your model and the statistical properties of the data.'O
     At the same time, limitations on numerical data availability mean it is often
impossible to estimate all parameters in a model. You must also develop the abil-
ity to estimate parameters judgmentally using expert opinion gleaned from inter-
views, workshops, archival materials, direct experience, and other methods (see
chapter 14). Parameters can also be estimated by developing a disaggregated sub-
model (see the example below).'l
     In practice, statistical and judgmental methods are used together. Knowledge
of the real system constrains the plausible range for many parameters; statistical
estimation provides a check on judgmental estimates.
     In a large model it is usually impractical to estimate all the critical parameters
simultaneously. Even when possible, simultaneous estimation can lead to problems
since large models are often underidentified (i.e., more than one set of parameter
values fit the data equally well). In these cases judgmental estimates grounded in
knowledge of the system are essential in selecting reasonable parameters.
     Partial model estimation (Homer 1983b) is also useful for parameter selection.
As in partial model testing for intended rationality (chapter 15), the modeler iso-
lates a key structure or decision rule, cutting the feedback loops in the full model.
The inputs to each decision rule or formulation are then driven by the actual his-
torical data and the parameters are chosen (judgmentally or formally) so the output


   'OTexts such as Berndt (1991) and Greene (1993) provide solid coverage of econometric
techniques and applications.
   "Response surface methods (e.g., Box and Draper 1987) allow you to capture the response of
a complex disaggregate model with a few equations. In essence, the behavior of the full model is
captured by a polynomial approximation corresponding to the f i s t few terms of the Taylor series
expansion of the underlying system in the relevant parameters and policy instruments. The approxi-
mation can then be embedded in a larger model.
868   Part VI Model Testing


      of the subsystem best fits the data (for examples see Homer 1983b; Fiddaman
      1997; Oliva 1996; and Taylor 1999).
           A caution: The statistical significance of parameters relating variables in an
      equation is not an indicator of the correctness of the relationship. Statistical signif-
      icance indicates how well an equation fits the observed data; it does not indicate
      whether a relationship correctly characterizes causal relationships in the real world.
      A statistically significant relationship between variables shows only that they are
      highly correlated and that the apparent correlation is not likely to have been the re-
      sult of mere chance. Asserting a relationship is causal is a value judgment to be
      made by considering all the evidence, numerical and qualitative.
           Using statistical significance as the test of model validity can also lead model-
      ers to reject equations describing important relationships. A relationship may be
      statistically insignificant simply because there are too few data points or because
      the data don’t vary enough. When direct knowledge of the system suggests a rela-
      tionship is real and important, you must include it, using your best judgment to es-
      timate its values even if the numerical data do not allow you to estimate its
      strength .

      Example: Statistical Estimation of Soft Variables
      Oliva (1996) developed a model to explore the determinants of service quality in
      high-contact settings and applied it to retail banking. As discussed in section 14.3,
      Oliva was able to estimate statistically the response of the workweek and time al-
      located to each customer to workload. Results showed that loan officers were
      nearly twice as willing to cut corners by spending less time with each customer
      than to work overtime when the workload was high. Oliva further hypothesized
      that loan officers’ standards for the time they should spend on each customer in-
      quiry were variable, adjusting over time to the actual time spent. The time spent
      with each customer correlated highly with the customers’ judgment about service
      quality.
           In many models with dynamic goals, norm adjustment is symmetric-norms
      rise as fast as they fall. Others suggest norm erosion is asymmetric, with quality
      norms falling more readily than they rise. Oliva tested for asymmetric norm ad-
      justment by estimating the time constants in the nonlinear smoothing structure de-
      scribed in section l l .4.l. Surprisingly, the estimates showed that while quality
      norms fell quickly when the workload was high, they never rose, even when the
      workload was light: The estimated value of the time constant for revising the time
      per customer norm upward was essentially infinite. Further discussions and review
      of the data showed that the organization did not have any instruments in place to
      monitor customer satisfaction and feed it back to the managers. Whenever work-
      loads were high, workers reduced the time they spent with each customer to clear
      the backlog and soon became habituated to the new levels. Without any way to
      measure the resulting drop in customer satisfaction, management interpreted the
      drop in quality as an improvement in productivity. When work was slow, the work-
      ers felt continuing pressure to meet the organization’s new, lower norms for the
      time spent per customer (appendix B provides further discussion).
           The formal estimation process revealed an important feature of the dynam-
      ics that prior work had not and motivated additional research that confirmed
Chapter 21 Truth and Beauty: Validation and Model Testing                         869



the results of the statistical estimation process. The combination of formal and
judgmental parameter estimation methods, fieldwork, and archival data analysis
yielded a more accurate and reliable understanding of the organization’s dynamics
than any method alone.

Example: Developing a Detailed Submodel
Parameters can often be estimated by statistical or modeling work below the level
of aggregation of the model itself. Homer (1999) developed a model designed to
improve the performance of a semiconductor equipment manufacturer’s field ser-
vice organization. An important structure in the model relates field service deliv-
ery to the availability of technicians and the extent to which technicians are
cross-trained on the company’s multiple product types. In the real system, there are
different technicians in different locations, each with his or her own skills, backlog
of work orders, and availability. The full model aggregated these different re-
sources and demands into a simple structure consisting of an aggregate backlog of
service requests and an aggregate capacity to provide service, both treated as con-
tinuous variables. Service levels were modeled as a simple function of the ratio
of the backlog and aggregate capacity, modified by a nonlinear effect of cross-
training. To test whether the aggregate structure was appropriate, Homer de-
veloped an independent submodel treating the arrival of work and dispatch of
technicians using a stochastic, queuing theory framework combined with a linear
programming algorithm for period-to-period optimization of service throughput.
Individual jobs and technicians were modeled as discrete entities with empirically
estimated probabilities for arrival and completion of work for each type of product
and job (e.g., repair, preventive maintenance, or engineering change). The detailed
submodel showed that the aggregate structure was acceptable for the purpose of
the full, strategic model and allowed Homer to derive the shape and values of the
nonlinear function governing the effect of cross-training.

21.4.5        Extreme Condition Tests
Models should be robust in extreme conditions. Robustness under extreme condi-
tions means the model should behave in a realistic fashion no matter how extreme
the inputs or policies imposed on it may be. Inventories can never drop below zero
no matter how large the demand may be. The demand for products must fall to zero
when the price rises high enough. Production cannot occur without materials,
labor, equipment, and other resources. Extreme condition tests ask whether mod-
els behave appropriately when the inputs take on extreme values such as zero or
infinity.
     Extreme condition tests can be carried out in two main ways: by direct inspec-
tion of the model equations and by simulation. You should examine each decision
rule (rate equation) in the model and ask whether the output of the rule is feasible
and reasonable even when each input to the equation takes on its maximum and
minimum values. Be sure to consider the response of the equation when all inputs
simultaneously take on their extreme values.
     You should also impose extreme conditions as policies in simulations of the
model. By using switches that zero out variables and test inputs such as the step
870   Part VI Model Testing


      and pulse you can simulate conditions such as the complete removal of all workers
      from the firm or a factor of one billion increase in the price of the firm’s product.
      In the former case, production must immediately go to zero. In the latter case, the
      demand for the firm’s products must immediately drop to zero. Such tests, termed
      “reality checks” by Peterson and Eberlein (1994), quickly uncover flaws, a great
      advantage in a large model. In addition, whole model extreme condition tests may
      reveal subtle flaws that direct inspection may miss. When an extreme condition
      simulation generates implausible behavior you should examine the equations of the
      affected formulations to identify the precise source of the flaw.

      Example: Extreme Conditions in the Energy System
      In 1979 I worked for the US Department of Energy. The department used a variety
      of models, including system dynamics models, to analyze energy demand, supply,
      prices, and so on. A critical issue was the feedback between the energy sector
      and the rest of the economy. Would energy price hikes reduce the gross na-
      tional product, boost unemployment, and accelerate inflation? What would be the
      economic consequences of another oil embargo? Lacking an in-house model of
      energy-economy interactions, the department solicited a proposal from a highly re-
      spected macroeconomic forecasting firm, which claimed its model could do the
      job. I was given the task of evaluating the suitability of the model. The first test
      I conducted was an extreme condition test. I asked what would happen to the GNP
      of the United States if all energy sources (oil, gas, coal, nuclear, hydro, etc.) in-
      stantly and unexpectedly disappeared. Suddenly deprived of all forms of energy,
      the GNP must rapidly drop close to zero (as soon as inventories are depleted).
      Accessing the model via a time-sharing link, I implemented the test. The result:
      The GNP went up.
           Examining the model equations showed that, consistent with its origins as a
      traditional demand-side Keynesian model, GNP was formulated as depending on
      aggregate demand. Aggregate demand consists of consumption, investment, gov-
      ernment expenditure, and net exports (the famous identity GNP = C + I + G + X
      familiar from introductory macroeconomics). C, I, and G were formulated as de-
      pending on factors such as consumers’ incomes, business profitability, interest
      rates, and so on. Output of goods and services did not require inputs of energy, and
      a 100% embargo did little. Why then did the GNP go up? Oil imports fell to zero,
      so net exports increased.
           You may object, as the model’s developers did, that the test was irrelevant
      since such extreme conditions could never arise in reality. The model replicated the
      historical behavior of the economy and the energy sector quite well, so, they ar-
      gued, it was a reliable guide to their likely behavior in the future. These arguments
      are mistaken.
           The test uncovered limitations of the model that rendered it unusable for our
      purpose. We needed to know how a physical shortage of oil (caused by possible
      embargoes) would affect the economy. A model in which production requires no
      energy cannot answer such questions. The energy sector had been tacked on as a
      set of ad hoc additions to the original model. Production drove energy consump-
      tion in the model but energy availability had no impact on production. Lacking
      such basic physical realities, the only way the modelers could answer the questions
Chapter 21 Truth and Beauty: Validation and Model Testing                           871


we posed was through still more ad hoc adjustments to model structure, or add-
factoring based on their mental models.
     The fact that a model replicates historical data well is irrelevant if it fails im-
portant extreme condition tests. Models are usually intended to design policies to
solve problems, improve performance, or analyze contingencies for which experi-
ence provides no guide. The goal of policy design is to move the system outside
the limited range of historical experience. Extreme condition tests provide a criti-
cal test of the extent to which models capture underlying physical realities and con-
straints that affect behavior outside the conditions observed in the past.


Extreme Condition Tests
For each of the following, use extreme condition tests to evaluate the proposed
formulations. If you identify any problems, propose a solution and show that your
solution passes the extreme condition test.

1. A firm operates a make-to-order system. Orders accumulate in a backlog
until they are shipped. An analyst proposes the following structure to model the
firm's orders, shipments, and revenues.
   Backlog = WTEGRAL(0rders - Shipments, Backlogb)                             (21-6)
   The order rate responds to price; the analyst assumes a constant elasticity
demand curve with elasticity ed < 0:
   Orders = Reference Orders * (PriceReference Price)"d                        (21-7)
    The firm recognizes revenue when the product is shipped:
   Revenue = Price * Shipment Rate                                             (21-8)
    Shipments are determined by capacity and capacity utilization:
   Shipment Rate = Capacity * Capacity Utilization                             (21-9)
   Capacity Utilization = ADesired ProductiodCapacity)                       (21- 10)
   Desired Production = Backlog/Target Delivery Delay                        (21-11)
 Assume the capacity utilization function is well formulated, withf(0) = 0,
f(1) = 1, andf(m) = f, = maximum utilization.
2. In Forrester's (1968) original market growth model production capacity PC
was modeled as the accumulation of net production capacity receipts PCR:
   PC = WTEGRAL(PCR, PC,J                                                    (21-12)
Net capacity receipts were determined by production capacity orders PCO with a
delay given by the production capacity receiving delay PCRD. Forrester assumed
a third-order material delay:
   PCR = DELAY3(PCO, PCRD)                                                   (2 1- 13)
The stock of capacity on order accumulated capacity orders less receipts:
   PCOO = INTEGRAL(PC0 - PCR, PCOOJ                                          (2 1- 14)
872   Part VI Model Testing


      The firm expands capacity by a net capacity expansion fraction, CEF, per year:
         PCO = PC * CEF                                                           (2 1- 15)
      The capacity expansion fraction depends on the perceived delivery delay relative
      to the company’s goal, as in chapter 15.
      3. Models of competitive dynamics among firms must model the demand for
      each firm’s products as it depends on factors such as price, availability, market-
      ing, quality, and so on. Consider the following formulation:
         Demand = a, + a,Price   + a,Delivery Delay + a,Advertising + a,Quality (21-16)
      The coefficients ai capture the response of attractiveness to each product at-
      tribute. The linear form of the equation facilitates estimation by regression.
      Estimation results show, as expected, that al and a, are negative while a3 and a,
      are positive.
           Consider also the loglinear variant of equation (21-16):
        Demand = a, * Price”1 * Delivery Delay”2 * Advertising+ * Quality“.       (21-17)
      where, again, a,, a, < 0 and a3, a, > 0.
      4. In a model of a complex product development project, an analyst proposes the
      following formulation for stock of work remaining and the rate at which work is
      completed:
        Tasks Remaining
          = INTEGRAL(New Tasks Assigned - Completion Rate, Tasks,)                (21-18)
        Completion Rate
          = MIN(Tasks RemainingDT, Labor * Productivity * Workweek)               (21-19)
      where DT is the time step used in the simulation. The backlog of tasks remaining
      aggregates activities including design, prototype fabrication, and testing. The
      modeler notes that the MIN function in (21-19) prevents the stock of tasks
      remaining from dropping below zero no matter how large the labor force.


      21.4.6       Integration Error Tests
      System dynamics models are usually formulated in continuous time and solved by
      numerical integration. You must select a numerical integration method and time
      step that yield an approximation of the underlying continuous dynamics accurate
      enough for your purpose. The results of your models should not be sensitive to the
      choice of time step or integration method; the wrong time step or integration
      method can introduce spurious dynamics into your model. Always test for such “DT
      error” by cutting the time step in half and running the model again. If the results
      change in ways that matter, the time step was too large. Continue until the results
      are no longer sensitive to the choice of time step. Likewise run the model with al-
      ternate integration methods. The integration error test should be the first simulation
      test you carry out, since failure here renders all model results meaningless. Appen-
      dix A describes the numerical integration process and various integration methods.
Chapter 21 Truth and Beauty: Validation and Model Testing                          873



Example: Discovering and Correcting Integration Error
Shantzis and Behrens (1973) developed a system dynamics model of the Tsembaga
tribe in Papua New Guinea. The Tsembaga, like many indigenous peoples in the
region, practiced slash and burn agriculture and also kept pigs, a major source of
wealth and status. Every 12 to 15 years they held an elaborate festival during
which most of the pigs were slaughtered, followed by the lifting of a taboo against
war with neighboring clans. During these wars about 10% of the population was
killed. After highly ritualized funerals, a truce was concluded and conflict was pro-
hibited until the next pig festival, at which time unavenged deaths from the last war
provided the impetus for the next cycle of conflict. Early western observers found
these rituals bizarre and took them as evidence for the savagery of indigenous peo-
ples. In a pathbreaking study, anthropologist Roy Rappaport (1968/1984) showed
how pig festivals and wars were triggered by population growth, thus preventing
the degradation of land fertility. Instead of a cruel and irrational ritual, the pig-war
cycle was actually a finely honed feedback system that kept the human and pig
populations within the carrying capacity of the environment, enabling the Tsem-
baga to live sustainably in their fragile forest ecosystem.
     Shantzis and Behrens created a system dynamics model to test Rappaport’s
theory. One of the earliest formal models integrating biological, agricultural, de-
mographic, and cultural variables, it endogenously represented the human and pig
populations, food production, and the quantity and fertility of the land. The pig fes-
tivals and wars were triggered endogenously as the pig and human populations be-
gan to outstrip food production. The model reproduced the observed behavior of
periodic festivals and wars. Shantzis and Behrens showed that the pig festivaywar
cycle kept Tsembaga society stable. Their policy analysis further showed that the
introduction of western culture and technology, such as a ban on war and improved
health care, could cause population to outstrip the carrying capacity of the land.
Declining land fertility and food production would then lead to starvation, forced
migration from their lands, and the destruction of their culture.
     Kampmann (1991) analyzed the robustness of these results. The original
model was completely documented and fully replicable. However, the model failed
the integration error test. The original model used a time step of 1 year. Shortening
the time step caused the behavior to change dramatically. With a small time
step the model generated a continuous small skirmish rather than an intense war
followed by a long truce. Instead of a great pig festival every decade, the daily
lunch was a ham sandwich.
     The time step in models is not a feature of reality but an artifact of the numer-
ical method used to solve the model. Hence the decision rules in models cannot de-
pend on the time step. Shantzis and Behrens were inadvertently using the long time
step as a behavioral parameter to control the duration of the war and the number of
casualties. The sensitivity of the results to the time step threw all their results into
question.
     Kampmann reformulated the model so that the duration and lethality of
the festival and war were specified as explicit parameters. He also corrected a
number of other formulation errors. The periodic pig-war festivals reemerged in
874   Part VI Model Testing


      the corrected model. Kampmann’s analysis identified a major error, but in the end
      the reformulated model strengthened the conclusions of the original study. l2

      21.4.7         Behavior Reproduction Tests
      Many tools are available to assess a model’s ability to reproduce the behavior of a
      system. Most common are descriptive statistics to assess the point-by-point fit.
      Point-by-point metrics compute some measure of the error between a data series
      Xd and the model output X, at every point for which data exist and then report
      some sort of average over the relevant time horizon. Table 21-5 lists some of the
      most common measures of point-by-point fit.
            The most widely reported measure of fit is R2, the coefficient of determination.
      R2 measures the fraction of the variance in the data “explained” by the model.
      If the model exactly replicates the actual series, R2 = 1; if the model output is
      constant, R2 = 0. R2 is the square of the correlation coefficient, r, which measures
      the degree to which two series covary.13
            The mean absolute error, MAE; mean absolute percent error, MAPE; mean ab-
      solute error as a percent of the mean, MAEIMean; and (root) mean square error,
      (R)MSE all provide measures of the average error between the simulated and ac-
      tual series. MAE weights all errors linearly; RMSE weights large errors much
      more heavily than small ones. Both measure the error in the same units as the vari-
      able itself. MAPE should not be used, of course, if the data series includes any
      points close to zero. In such a case, the MAE divided by the mean of the data pro-
      vides a more robust dimensionless measure.
            Which measures are best? MSE (and RMSE) penalize large errors far more
      than small ones; usually there is no strong basis for preferring RMSE over MAE.
      The MAPE and MAE/Mean provide dimensionless metrics for the error, which are
      easier to interpret. R2, though it is widely reported and your audience may expect
      it, is actually not very useful. Two series with the same absolute error can generate
      very different values for R2 depending on their common trend. Consider the situa-
      tion X, = X,exp(gt); X, = X, + e. The data and model grow exponentially at the
      same rate g and the model is perfect except for a random error, e. The higher the
      growth rate, the greater the correlation r between the model and data and, there-
      fore, the higher the value of R2, though the error between the model and data is the
      same in all cases.
            It is important to know the sources of error as well as the total size of the error.
      Large errors may be due to a poor model or a large amount of random noise in the
      data. The total error may be large if a mode of behavior in the real system is delib-
      erately excluded as irrelevant to the model purpose. While there is ultimately no


          l2Karnpmann’scritique of the Tsembaga model provides an exemplary application of the tests
      described in this chapter and is well worth consulting, whether your main concern is anthropology,
      biology, or business (see also chapter 14).
          I3Thetraditional formula for R2 used in regression analysis, R2 = 1 - 2e2/Z(X, -  x,)’,
      where the error e = X, - Xd, assumes that the means of the simulated and actual series are equal
      (bias = 0). The equivalent formulation R2 = r2 works even when there is a bias.
                           Chapter 21 Truth and Beauty: Validation and Model Testing                                875



TABLE 21-5
Common summary statistics for assessing model fit to data

 Metric              Definition                                 Formula
 R2                  Coefficient of determination; the
                     fraction of the variance in the
                     data “explained” by the model
                     (dimensionless). r = correlation
                     coefficient between model and
                     data series
 MAE                 Mean Absolute Error (units)
                                                                MAE =    n1 E Ix,     -   XdI

 MAPE                 Mean Absolute Percent Error
                      (dimensionless)                           MAPE=-~
                                                                    n
                                                                                Ixm    - xdl;
                                                                                       xd
                                                                                                (multiply by 100 for %)

 MAE/Mean             Mean Absolute Error as a fraction         MAE/Mean = MAE/%; (multiply by 100 for 70)
                      of the mean (dimensionless)
  (H)MSE              (Root) Mean Square Error
                      (RMSE: units; MSE: units’)
                                                                      1
                                                                MSE = -
                                                                      n
                                                                           2 (X,      -     xd)2; RMSE =   w.
 Theil’s              Decomposes MSE into three
 Inequality           components: bias (UM),unequal
 S’tatistics          variation (Us), and unequal
                      covariation (Uc) (dimensionless);
                          +
                      UM us + uc = 1



All summations are carried out over the set of data points.



                           substitute for plotting the simulated and actual data together, several statistical
                           methods help decompose the error into systematic and unsystematic components.
                                The Theil inequality statistics (Theil 1966) provide an elegant decomposition
                           of the error by dividing the MSE into three components: bias, unequal variation,
                           and unequal covariation. Bias arises when the model output and data have different
                           means. Unequal variation indicates that the variances of the two series differ.
                           Unequal covariation means the model and data are imperfectly correlated, that is,
                           they differ point by point. Dividing each component by the MSE gives the fraction
                           of the MSE due to bias (UM), the fraction of the MSE due to unequal varia-
                           tion (Us), and the fraction of the MSE due to unequal covariation (Uc). Since
                                 +
                           UM Us + Uc = 1, the inequality statistics provide an easily interpreted break-
                           down of the sources of error. Table 21-6 illustrates the interpretation of the Theil
                           statistics for different situations.
                                A large bias, indicated by both a large MSE and a large UM,reveals a system-
                           atic error, as seen in case (a). Errors due to bias are potentially serious and are usu-
                           ally due to errors in parameter estimates. Errors due to unequal variance may also
                           be systematic. When unequal variation dominates the MSE, the model and data
876                        Part VI Model Testing


TABLE 21-6 Interpretation of the Theil inequality statistics

                     Example                    UM Us Uc Characterization                        Interpretation
  a.                                             1      0        0   X,=X,+      BIAS            Systematic error:
                                                                     Simulated variable          bias in model should
                                                                     equals actual data          be corrected
                                                                     translated by a bias        by parameter
                                                                                                 adjustment

  b.                                             0      1        0   x, = % f k(Xd      -

                                                                     Simulated variable is
                                                                                            x)   Systematic error:
                                                                                                 model and data
                                                                     a stretched version of      have different trends
                                                                     the actual data about
                                                                     their common mean

  C.                                             0      1        0   Same as above          Systematic error:
                                                                                            model and data
                                                                                            have the same
                                                                                            phasing but
                                                                                            different amplitude
                                                                                            fluctuations
 d.                                              0      1        o   X, = X,; xd = % + f(t) Systematic error
                                                                     Simulated variable     if r-mkl Purpose
                                                                     equals mean of data;   involves study of the
                                                                     actual has noise or    cycles  in the data.
                                                                     cycles. Model and      Unsystematic if
                                                                     data are uncorrelated cycles and noise
                                                                     because model          are not relevant to
                                                                     variance = 0           the purpose
                                                                 1   xd =     + Asin(wt)         Systematic if
                                                                     x, = xd+ Asin(wt - p) phasing important
                                                                     Model fluctuates with       to purpose and if
                                                                     the same mean,              model driven by
                                                                     amplitude (A), and          historical data;
                                                                     frequency (w), as           unsystematic if
                                                                     data but with a             model driven by
                                                                     phase shift (p).            random noise
                                                0       a                               +
                                                             I - a X, = f(t); Xd = f(t) e(t)     Model has same
                                                                   Model tracks actual           mean and h-ends as
                                                                   data except for an            data but differs from
                                                                   error term e(t) with          data Point-bY-Point.
                                                                   zero mean.                    Unsystematic error
                                                                                                 unless purpose is
                                                                                                 to study the cycles
                                                                                                 in the data
“Data” shown by solid line; “simulation” shown by dashed line.
Chapter 21 Truth and Beauty: Validation and Model Testing                                      877



match on average and are highly correlated but the variation in the two around
their common mean differs. One variable is a stretched out version of the other. In
case (b), Us is large because the trend in the two variables is different. Such a case
reveals systematic error and directs attention to the assumptions of the model. Sys-
tematic error is also the verdict in case (c), in which the model does not capture the
magnitude of a cyclical mode in the data, though the phasing is correct. Such a
case would direct attention to the factors controlling the amplitude and damping of
the cycle.
     If both series have the same mean (UM= 0) and either the model or data series
is nearly constant, then Uc will be small because the standard deviation s, or s d
will be small. As shown in case (d), the error would reflect random noise or a
cyclic mode in one of the series not present in the other. The interpretation depends
on the purpose of the model. If the model is designed to investigate the cycle in the
data, failure to generate the cycle would clearly be a systematic error. If the pur-
pose of the model is analysis of long-run behavior that abstracts from short-term
movements, failure to capture the cycle is unimportant. The cycle becomes unsys-
tematic noise relative to the model purpose.
     If the majority of the error is concentrated in unequal covariation, Uc, the
model captures the mean and trends in the data well, differing from the data only
point by point (cases e and f). These cases might indicate a fairly constant phase
shift of a cyclical mode otherwise reproduced well. More likely, a large Uc indi-
cates the presence of noise or cyclical modes in the data series not captured by the
model. When Uc is large the majority of the error is unsystematic; a model should
not be faulted for failing to match the random component of the data.
     The Theil statistics help you characterize the sources of error. Ideally, the error
(indicated by MAPE, RMSE, etc.) should be small and unsystematic (concentrated
in Uc). Large errors and large bias or unequal variation fractions indicate system-
atic error and should lead to questions about the assumptions of the model. The cri-
teria for deciding whether an error is large or systematic depend on the purpose of
the model. If the errors arise from modes of behavior excluded from the purpose,
then the errors do not compromise the utility of the model for that purpose.
     Error measures such as MAPE and R2 measure the point-by-point correspon-
dence of the model and data. There are several circumstances in which you should
not expect your model to correspond to the data on a point-by-point basis. Many
systems, including the supply chains and commodity markets examined in chap-
ters 17-20, selectively amplify certain frequencies in the random shocks that
constantly perturb them. Since no model can capture all the random variations in
the environment, model dynamics can diverge from the data even ifthe model is
pe$ectZy specified. l4 Further, in path-dependent systems small differences in ran-
dom events can dramatically alter the trajectory of the system, including its ulti-
mate equilibrium (see, e.g., Figure 10-25). The data might show a certain product


   141nchaotic systems it is even worse. Because chaotic systems have the property known as
sensitive dependence on initial conditions, the model diverges from the true system exponentially
even when there are no random shocks, given only a small error in initial conditions.
878                   Part VI Model Testing


 FIGURE 21-1
Noise destroys
point-prediction
ability
Two simulations
of the inventory-
workforce model in
section 19.2 with
random noise in                   0.90-
labor productivity.
The noise se-                             1   ’   1   .     l   ,   I   .   ,   ,   ,   ,   I   ,   ,   ~   ,


quence in produc-
tivity changes in
week 200.
                      growing to dominate its market. Running the model with different random pertur-
                      bations might cause that product to win sometimes and lose to the competition
                      sometimes. The real world that generated the data can be thought of as just one re-
                      alization of the process; small differences in unobservable perturbations might
                      have led to a completely different outcome.
                           In general, the greater the extent to which the model’s dynamics are driven by
                      exogenous inputs, the greater the point-by-point correspondence of the model and
                      data should be. The exogenous inputs, including their blips and dips, force the
                      model to dance to a particular beat. In a model that is not forced by any historical
                      data series it is often necessary to excite the model’s latent modes of behavior with
                      random noise. Even when the random noise is drawn from the correct distribution,
                      the point-by-point values will differ from historical experience, and so will model
                      output.
                           Figure 21-1 illustrates this dynamic with two simulations of the inventory-
                      workforce model developed in chapter 19. The system is disturbed from equilib-
                      rium by a random variation in labor productivity with a standard deviation of 5%
                      and a correlation time of 4 weeks (see appendix B). These random shocks cause
                      the system to oscillate irregularly. One simulation can be interpreted as the real
                      data and the other, as the output of the model. The model is a perfect replica of the
                      real system-identical structure, initial conditions, and parameters. The trajectories
                      of the two simulations are identical as long as the “model” is driven by exactly the
                      same random shocks as the “real system.” Beginning in week 200, the random
                      shocks perturbing the model begin to differ. The random variations are drawn from
                      the same distribution, with the same variance and correlation time, but differ point
                      by point. The behavior of the model quickly diverges from the data. The inertia of
                      the system causes the trajectories to remain close for only a few weeks; after that
                      there is no point-by-point correspondence between the model and the real system
                      though the model is perfect. Obviously, point-by-point measures of error such as
                      R2, MAPE, or RMSE would be grossly misleading as indicators of the realism and
                      utility of the model.
                           Point-by-point error measures are not meaningful when a model is highly sen-
                      sitive to noise. Instead, a good model should exhibit the same modes of behavior
Chapter 21 Truth and Beauty: Validation and Model Testing                                         879


observed in the data. Fluctuations should have the same frequencies and am-
plitudes. The phase relationships (leads and lags) among the variables should be
the same as observed in the data. The variability of features such as amplitude,
frequency, and phase lags should also correspond to the data. The ability of a
model to generate the appropriate patterns of behavior can be assessed qualita-
tively, by judgment, or statistically. Tools such as spectral analysis measure the
strength of fluctuations at each frequency. The autocorrelation function quantifies
the inertia or persistence in a variable; cross-correlation functions show how one
variable depends on current and past values of another. Barlas (1989, 1990)
describes how these and related tools can be used to quantify the correspondence
of the model and data in terms of relative amplitudes, frequencies, phase lags, and
other relationships.
     Even when you use statistical measures to assess the correspondence of the
model to the data you should always plot the simulated and actual data together.
Examine the model to see if it captures asymmetries and other subtle features of
the behavior observed in the data.
     Beware a modeler who asserts that the model’s ability to fit the data indicates
that the model is valid or confirms the model. Any such assertion is logically fal-
lacious. Behavior reproduction tests cannot prove a model is correct or reliable. To
argue that fitting the data implies that the model must be correct or superior to
other models commits the fallacy of affirming the consequence: There may be
many models that replicate the data well; observing that one does can never show
that the behavior of the real system was generated by any particular structure.
     As shown in section 9.3.2, different models can fit a data set equally well yet
give radically different forecasts or policy results outside the historical range. In-
deed, given any set of data, there always exists an infinite number of models that
fit those data to any arbitrary degree of accuracy you care to specify, all yielding
different behavior outside the range of experience.l5
     The proper use of the behavior reproduction test is to uncover flaws in the
structure or parameters of the model and assess whether they matter relative to the
purpose. Instead of showing how well your model fits, you should point out to
your clients all the places it doesn’t. These discrepancies mark the trails that can
guide you to erroneous parameter estimates and inappropriate assumptions you
should revise before using the model for policy analysis. Every discrepancy should
be discussed. Those discrepancies you believe are significant must lead to model
revision, until you and your client agree that the remaining differences between the
behavior of the model and the data do not matter to the purpose and need not be
corrected. The revisions you undertake to resolve important discrepancies between
model behavior and data must also be consistent with all the other formulation
principles discussed above. It is not acceptable to introduce fudge factors or ex-
ogenous variables whose sole function is to improve the historical fit of the model.


    I5This is because any data set can be approximated arbitrarily well by different families of func-
tions, such as the Taylor series or Fourier series, if enough terms are included. Adding additional
higher-order terms to these functions changes their behavior outside the range of historical data.
880   Part VI Model Testing


      Doing so serves only to lull the client into accepting the model while covering up
      its underlying flaws.

      Example: Capital Punishment
      What is the effect of capital punishment on the murder rate? This emotionally
      charged issue has been the subject of many empirical studies. Often, regression
      techniques are used to estimate how the murder rate differs between states with and
      without the death penalty. Learner (1983) conducted a boundary adequacy test by
      exploring the robustness of such regressions to different sets of explanatory vari-
      ables. The dependent variable is the murder rate per 100,000 people, and the ex-
      planatory variables include measures of deterrence such as the probability of
      execution given conviction for murder, the median time served given conviction,
      and the probability of conviction given arrest. Of course, since the different states
      vary in more ways than whether they execute convicted murderers, the regressions
      must include additional explanatory variables in an attempt to control for these
      other sources of variation. The choice of these “nuisance variables” is a matter of
      judgment, and different investigators select different explanatory variables based
      on their ideological perspective. Learner selected a set of control variables com-
      monly used in such studies, including economic indicators (e.g., median family or
      personal income, the fraction of households below the poverty line, the unemploy-
      ment rate, labor force participation) and social variables (e.g., racial composition,
      the fraction of the population younger than 25, the fraction of the population living
      in large cities, the fraction of two-parent families).
           Selecting different sets of explanatory variables gives wildly different results,
      all statistically significant: A single execution could deter as many as 29 murders
      or actually lead to an increase of more than 12 murders. The extreme sensitivity of
      the results to choice of model variables left Learner (1983, p. 42) “with the feeling
      that any inference from these data about the deterrent effect of capital punishment
      is too fragile to be believed.”

      21.4.8 Behavior Anomaly Tests
      Data limitations often mean it is not possible to establish the significance or
      strength of important relationships or formulations by statistical means. Behavior
      anomaly tests examine the importance of these structures by asking whether anom-
      alous behavior arises when the relationship is deleted or modified. Anomalous be-
      havior generated by deletion of a relationship provides you with some evidence for
      its importance.
           Loop knockout analysis is a common method to search for behavior anomalies.
      In loop knockout tests you zero out a target relationship. For example, in decision
      rules of the form Corrective Action = (Desired State - State)/Adjustment Time,
      you knock out the loops passing through the corrective action by setting the
      adjustment time to an essentially infinite value. You can also eliminate loops by
      setting the delay times in information delays to infinity and by setting nonlinear
      functions y = f(x) to unity for all values of x.Anomalous behavior resulting from
      a knockout test suggests the importance of the loop and may help establish a plau-
      sible range for the parameters and relationships.
Chapter 21   Truth and Beauty: Validation and Model Testing                      881



     Loop knockout analysis can be revealing when the model is operating under
historical conditions but is particularly effective in conjunction with extreme con-
dition tests. Often a loop is not active under normal operating conditions but be-
comes dominant in unusual circumstances. If a loop knockout test generates
bizarre or physically impossible behavior under extreme conditions you have evi-
dence that the relationship is important and must be included, even if it is not nor-
mally active and cannot be estimated statistically from the data.
     Another form of behavior anomaly test replaces a disequilibrium structure
with a simplified structure that assumes a subsystem is in equilibrium. For exam-
ple, perception and material delays can be eliminated, in effect assuming decision
makers can instantly recognize changes in the states of the system and instantly al-
ter those states. Senge (1978, 1980) used behavior anomaly tests as a complement
to econometric estimation to show that certain disequilibrium formulations were
important in capital investment (section 11.5). For example, assuming manu-
facturing firms based capital investment only on their forecast of orders, implicitly
assuming inventories and backlogs were always in equilibrium, generated implau-
sible behavior under both historical and extreme conditions.

21.4.9        Family Member Tests
The family member test asks whether the model can generate the behavior of other
instances in the same class as the system the model was built to mimic. A model of
corporate growth should not only explain why one particular company grew but
also why some other companies, with different policies and parameters, experience
growth punctuated by periodic crises, why some stagnate, and why some fail alto-
gether (Figure 3-6). A model of urban growth such as Forrester’s Urban Dynamics
model, “with appropriate choice of parameters . . . should behave like cities as
different as New York, Dallas, . . . Berlin and Calcutta” (Forrester and Senge 1980,
p. 221). Chapter 20 showed that the generic commodity model generated the cyclic
behavior observed in the pulp and paper industry. It should also generate the ap-
propriate frequencies, amplitudes, phase relationships, and other characteristics ob-
served in commodities such as copper, cocoa, and coffee when the parameters
characterizing these commodities are used. With suitable structural changes to rep-
resent livestock, the same model should generate the hog cycle when calibrated
with hog gestation times, litter sizes, and so forth, and the cattle cycle when cali-
brated with cattle parameters.
     The more diverse the instances of a system a model can represent the more
general the theory it embodies. The family member test is particularly helpful
when the class of systems the model addresses includes a wide range of different
patterns of behavior. You should be suspicious of any model that can exhibit only
a single mode of behavior. Consider innovation diffusion. Models such as the Bass
diffusion model (chapter 9) can only generate one mode of behavior: S-shaped
growth. In reality, many new products and new innovations fail. Others fluctuate
as they move in and out of fashion. A general innovation diffusion model should be
capable of capturing all these patterns. In contrast to the simple growth models,
Homer (1983a, 1987) developed a rich behavioral model for the diffusion of new
medical technologies. Besides the basic word of mouth and marketing feedbacks
882   Part VI Model Testing


      in the Bass model, it included endogenous technological progress, experience di-
      lution and learning curves among clinicians, changes in the indications governing
      the use of the technology, changes in patient outcomes, and follow-up studies as-
      sessing the effectiveness of the new technology. The model successfully replicated
      very different emergence patterns for several medical innovations ranging from
      highly successful devices such as the cardiac pacemaker, to failures, to an antibi-
      otic whose sales fluctuated as side effects were discovered and new applications
      were found. The model has since been used to examine new medical technologies
      ranging from drugs to artificial skin.

      21.4.1 0       Surprise Behavior Tests
      Discrepancies between model behavior and expectation indicate that there are
      flaws in the formal model, the mental model, or both. Often, of course, discrepan-
      cies between model output and your understanding of the system’s dynamics indi-
      cate defects in the formal model. Occasionally, however, it is your mental model
      and your understanding of the data that require revision. The surprise behavior test
      is passed when a model generates a certain behavior, previously unrecognized, and
      it does indeed occur in the real system. Einstein’s theory of general relativity pro-
      vides a famous example. Einstein suggested that gravity bends the fabric of space-
      time, causing light to follow what appear to be curved paths. In 1919 the British
      astronomer Sir Arthur Eddington tested the theory by photographing stars whose
      light passed near the sun during a total eclipse. General relativity predicted that the
      light from these stars would curve by a certain amount as it passed close by the
      sun. Eddington showed that the apparent positions of these stars, briefly visible
      during the eclipse, were indeed shifted by an amount consistent with the predic-
      tions of Einstein’s theory. Finding the unexpected behavior gave general relativity
      a powerful boost.
           To take an example from business, Forrester once developed a model for a
      large automotive components manufacturer. The company had been losing market
      share for some years despite the technical superiority of their products. Many in
      the company blamed increasing competition. Most assumed market share was
      eroding faster during expansions than recessions, reasoning that customers would
      turn to the competition only when the firm’s products were in short supply. How-
      ever, in the simulations market share fell faster during recessions than booms.
      Initially, Forrester suspected there was a problem in the way he had captured
      the firm’s inventory management policies. Further testing, however, revealed no
      errors. The counterintuitive result arose from the firm’s extreme aversion to
      holding inventories. Whenever orders turned down, they slashed part orders and
      production so aggressively that the product was actually less available during mar-
      ket downturns than during expansions. A close review of the data showed that
      market share was in fact falling fastest during recessions. This surprising result
      eventually prompted a change in the firm’s production policies (Forrester, personal
      communication).
           Note that the surprise behavior test does not require the model to predict future
      events such as who will win the Kentucky Derby next year. The sun had been
      warping space-time all along, but until Einstein suggested the surprising result that
Chapter 21 Truth and Beauty: Validation and Model Testing                        883


gravity could bend light, no one thought to look. So it is with models of less cos-
mic significance: Until Forrester’s model suggested the counterintuitive result that
product could actually be less available during recessions than booms, the idea that
recessions led to product gluts went unchallenged. We never have all the data, nor
the time to search for all the important patterns. A main benefit of modeling is sug-
gesting what to look for.
     For the surprise behavior test to be effective you must analyze model behavior
closely. Look at the behavior of all variables, not only the major indicators. Track
down the sources of all unexpected or anomalous behavior (Mass 1991). Like any
good scientist you should keep a laboratory notebook that documents your work.
You must also overcome the problems of hindsight bias and reconstructive mem-
ory. After you present your analysis it is common for the client or audience to
claim that the results are obvious, saying “You don’t need a model to figure that
out” or “I knew it all along.” Because modeling is iterative, learning is often grad-
ual, and people find it hard to remember how they perceived the situation before
the project began. To overcome hindsight bias you should carefully document the
mental models of the client team prior to the modeling effort (an important part of
the process of establishing the purpose of the effort in any case).

21.4.11         Sensitivity Analysis
Since all models are wrong you must test the robustness of your conclusions to un-
certainty in your assumptions. Sensitivity analysis asks whether your conclusions
change in ways important to your purpose when assumptions are varied over the
plausible range of uncertainty.
    There are three types of sensitivity: numerical, behavior mode, and policy
sensitivity.
    Numerical sensitivity exists when a change in assumptions changes the nu-
merical values of the results. For example, changing the strength of the word of
mouth feedback in an innovation diffusion model will change the growth rate for
the new product. All models exhibit numerical sensitivity.
    Behavior mode sensitivity exists when a change in assumptions changes the
patterns of behavior generated by the model. For example, if plausible alternative
assumptions changed the behavior of a model from smooth adjustment to oscilla-
tion or from s-shaped growth to overshoot and collapse, the model would exhibit
behavior mode sensitivity.
     Policy sensitivity exists when a change in assumptions reverses the impacts or
desirability of a proposed policy. If cutting prices boosted market share and prof-
itability under one set of assumptions but led to ruinous price wars and bankruptcy
under another, the model would exhibit policy sensitivity.
     The types of sensitivity of concern in any project depend on the purpose of the
model. Numerical sensitivity matters a great deal in the models NASA uses to plan
the trajectory of the space shuttle. The purpose of these models demands tremen-
dous precision, and there is little uncertainty in model structure or the laws of
physics that govern the dynamics. In models of human systems, however, numeri-
cal sensitivity may matter little, if at all. The purpose of most business models is
not to predict when the next sales slump will come but to redesign the supply chain
884   Part VI Model Testing


      so sales are more stable; not to predict what profits will be next quarter but to de-
       sign policies to help the firm become profitable. For most purposes what counts is
      behavior mode sensitivity and especially policy sensitivity.
           Sensitivity analysis requires much more than varying parameters. You must
      also consider the sensitivity of your results to assumptions about the boundary of
      the model, to changes in the level of aggregation, and to changes in the way peo-
      ple are assumed to make decisions. The uncertainty in parameter values is impor-
      tant and must be tested. But models are typically much more sensitive to
      assumptions about the boundary and formulations than to uncertainty in numerical
      values.
           In assessing sensitivity to parametric assumptions you should first identify the
      plausible range of uncertainty in the values of each parameter or nonlinear rela-
      tionship. You should then test the sensitivity to those parameters over a much
      wider range. As discussed in section 8.2.5, people tend to be overconfident in their
      judgments. Judgmental parameter estimates are likely to be more uncertain than
      people’s intuitive confidence bounds suggest. Overconfidence also arises when pa-
      rameters are estimated statistically. Formal estimation procedures such as regres-
      sion yield confidence bounds around the best estimate. The estimated value of, say,
      the price elasticity of demand might be -0.5, with the 95% confidence bounds
      ranging from -0.4 to -0.6, indicating that there is only a 5% chance that the true
      value lies outside this range. These confidence bounds likely underestimate the
      true uncertainty in the parameter because they account only for one source of un-
      certainty-sampling error. The confidence bounds estimated in regression do not
      include the effects of measurement error, faulty specification of the model, or vio-
      lations of the maintained hypotheses of the regression method. These sources of er-
      ror are likely to be much larger than the estimated standard errors reported for the
      regression coefficients, but because they are difficult or impossible to quantify they
      are often ignored. A good rule of thumb is to test over a range at least twice as wide
      as statistical and judgmental considerations suggest, though consideration of the
      sources of uncertainty in particular cases may suggest a much wider range.
           Most system dynamics and simulation software packages include automated
      sensitivity analysis tools. First, you specify which parameters to vary, then provide
      a range of values for each. The software then runs the model as many times as you
      like, using the specified values for each parameter, either one at a time (univariate
      testing) or all at once (multivariate testing).
           Comprehensive sensitivity analysis is generally impossible even when re-
      stricted to parametric sensitivity. Since most models are significantly nonlinear the
      impact of combinations of assumptions may not be the sum of the impacts of the
      assumptions in isolation. Comprehensive sensitivity analysis would require testing
      all combinations of assumptions over their plausible range of uncertainty. The
      number of combinations is overwhelming even in models of modest size. Given
      the limited time and resources in any project, sensitivity analysis must focus on
      those relationships and parameters you suspect are both highly uncertain and likely
      to be influential. A parameter around which no uncertainty exists need not be
      tested. Likewise, if a parameter has but little effect on the dynamics it need not be
                     Chapter 21 Truth and Beauty: Validation and Model Testing                                                      885



FIGURE 21-2                        100                .-".   I                     I


Best and worst
case sensitivity
ana.lysis                                                                                   Best
Simulations of the
new-product                                                                                (I*-

                                                                                                ---   *--.
diffusion model in
                                                                                                              -e__xII___-




Figure 9-22.
Best case:
Advertising
                                                                   --...._._...-
                                                                              I    ~   ....__.._._..-..-......*..- ......_.......
                                                                                                          ~




Effectiveness =
0.75 * Base Case;
Contact Rate =
0.75 * Base Case;
Consumption per
                     tested even if its value is highly uncertain because estimation errors are of little
Adopter = 2 *
Base Case.           consequence.
                          A number of tools help you explore sensitivity efficiently. One common
Worst case:
                     method is to define best and worst case scenarios. In the best (worst) case scenario
Advertising
Effectiveness = 2    you set the values of all parameters and relationships to the values most (least) fa-
* Base Case;         vorable to the outcomes you desire or the policies you want to test. Consider the
Contact Rate =       new-product diffusion model described in Figure 9-22. The model relates sales to
1.5 * Base Case;     advertising, word of mouth, and consumption per capita. Suppose your clients are
Consumption per      using the model to plan capacity acquisition. They worry about boom and bust,
Adopter = 0.5 *      where sales of a new product initially rise very rapidly only to collapse as the mar-
Base Case.           ket saturates, leaving them with excess capacity. The worst case scenario to ad-
                     dress their concern might assume relatively strong word of mouth and advertising
                     effects and low replacement purchases per capita. The best case scenario might
                     assume weak word of mouth and advertising effects, and high consumption. Fig-
                     ure 21-2 compares these scenarios to the base case. In the base case, the effective-
                     ness of advertising is O.Ol/year, the contact rate is 100/year, and consumption per
                     adopter is 0.2 units/year/adopter. The best (worst) case sets advertising effective-
                     ness to 0.0075 (0.02), the contact rate to 75 (150), and per capita consumption to
                     0.1 (0.4). In the base case, sales fall to about one-third of peak levels when the
                     market saturates. The pattern of behavior in the best and worst cases is the same,
                     but the implications for capacity acquisition are very different. In the best case,
                     slower demand growth and higher replacement consumption mean the drop from
                     the peak is only about 40%. Higher consumption also means the peak sales rate
                     is about the same as the base case. In the worst case, demand peaks after just
                     1.5 years, then plummets by 90% over the next year. The best and worst cases pro-
                     vide bounds for the behavior the firm is likely to face.
                          The extreme situations represented by best and worst cases are not the most
                     likely outcomes. Monte Carlo simulations allow you to generate dynamic confi-
                     dence intervals for the trajectories of the variables in your models. In Monte Carlo
                     analysis, you specify a probability distribution that characterizes the likely values
                     of each parameter. For example, you might assume the values of each parameter
886                   Part VI Model Testing


 FIGURE 21-3                           100
Dynamic                                                                              50%
confidence bounds
from multivariate
                                   -ka
                                        75

sensitivity analysis          $turn
                                     2
Simulation of the
                              U    S
                               8 = 50
new product
diffusion model in
                               z 5-.-
                                        25
Figure 9-22,
showing the
confidence bounds                        0
for sales from a                           0   1         2        3        4          5        I
sample of 500                                                    Year
simulations.
Advertisinu
Effectiveness,       are distributed normally around your best estimates and specify the standard devi-
Contact Rate, and ation for each. The software randomly draws a value for each parameter from the
Consumption per      distributions you choose, then simulates the model. The trajectories generated in a
Adopter distributed large sample of simulations define dynamic confidence bounds for each variable.
normally with             Figure 21-3 shows the results of a Monte Carlo simulation of the product dif-
standard devia-      fusion model. The figure shows the 50%, 75%, and 95% confidence bounds for
tions of 25%.        sales in a sample of 500 simulations. Advertising effectiveness, the contact rate,
                     and per capita consumption are all assumed to be distributed normally and inde-
                     pendently with standard deviations of 25% of their base case values.16 Given these
                     assumptions, there is a 50% chance that sales will be between about 35 and 75 mil-
                     lion unitdyear in year 2 and a 95% chance that sales will be between 10 and 90
                     million unitdyear. Note how the confidence intervals widen during the growth
                     phase, then narrow again as the market stabilizes. The uncertainty in sales is much
                     greater during the growth phase because the positive word of mouth feedback
                     dominates. Small changes in the parameters controlling the word of mouth loop
                     compound to yield large differences in peak sales. After the market saturates, word
                     of mouth and advertising no longer matter, and the only remaining uncertainty (in
                     this simple analysis) is in replacement consumption per capita. The interactions of
                     the feedback loops and accumulations in dynamic models mean that the dynamic
                     confidence bounds generated by multivariate sensitivity analysis can be very dif-
                     ferent from a distribution of a given variance around the base case traje~tory.'~

                         16Theseemingly natural assumption that each parameter is independently distributed is actually
                     not realistic. Typically, a model is calibrated to data. Varying the parameters independently results
                     in many combinations that significantly degrade historical fit, indicating that these combinations
                     are much less likely than the independence assumption would suggest. Suppose the base case
                     trajectory for sales fit the historical data well. With independent sampling, all three parameters in
                     the sensitivity runs will many times take on high values, leading the model to grossly overestimate
                     historical sales. In reality, if word of mouth were stronger than assumed in the base case the ef-
                     fectiveness of advertising and consumption per capita would have to be smaller than their base
                     case values for the model to correspond reasonably well to the data. Ford (1990) describes how to
                     account for such correlations in multivariate sensitivity analysis.
                         "In interpreting dynamic confidence bounds remember that they represent the envelope of
                     values in a sample of simulations and not a particular trajectory. For example, sales do not follow
                     the path of the upper 95% confidence interval in any of the simulations.
Chapter 21 Truth and Beauty: Validation and Model Testing                                     887


     Sensitivity results such as these can help the firm decide how much dedicated
capacity to build and how much capacity to lease or outsource so it can meet peak
demand while avoiding excess capacity when the market saturates.”
     Another sensitivity analysis tool, dubbed the “Automated Nonlinear Test” or
ANT by Miller (1998), asks whether parameter values can be found that generate
anomalous results. ANT analysis is similar to policy optimization. In policy opti-
mization the modeler specifies an objective function such as maximizing the pres-
ent value of firm profits. The modeler then selects a set of policy instruments, such
as the parameters in the decision rules for pricing, marketing expenditure, and ca-
pacity planning. The software then finds the set of parameters that maximizes the
objective function. Many system dynamics and simulation packages have built in
policy optimization capability. In ANT analysis, the modeler specifies an objective
function designed to break the model by finding unrealistic behavior.
     Miller (1998) demonstrated the ANT using the WORLD3 model (Meadows et
al. 1974). The base case of the model generated an overshoot and decline of world
population sometime before the year 2100 (see section 12.1.5). By setting the ob-
jective function to maximize the world population in the year 2100, the ANT auto-
matically identified combinations of parameters that kept population from
declining (within the time horizon). If any of these parameter combinations were
plausible, the ANT would call the results of the study into question. The ANT is a
very flexible tool. Adding a term to the objective function that reduces the payoff
as the square of the number of perturbed parameters increases causes the ANT to
find the most influential parameters (with respect to the specified objective func-
tion), automating the search for high leverage points. ANTs can also be used to do
traditional policy optimization. Any general-purpose optimization method suitable
for rugged landscapes with multiple optima can be used in ANTs. Miller compared
hill-climbing and genetic algorithms as optimization methods, finding both worked
well and significantly outperformed traditional multivariate Monte Carlo analysis.
     Miller’s analysis of the WORLD3 model showed that the range of populations
generated in the year 2100 is wide. The ANTs also found several of the high lever-
age parameters. The fundamental mode of behavior, however, remained overshoot
and collapse, showing that the model exhibits significant numerical sensitivity but
low behavior mode sensitivity. Miller did not test for policy sensitivity, though the
ANT technique could be used for this purpose.

21.4.1 2         System Improvement Tests
The ultimate goal of modeling is to solve a problem. System improvement tests ask
whether the modeling process helped change the system for the better. To pass the
test, the modeling process must identify policies that lead to improvement, those
policies must be implemented, and the performance of the system must actually
improve. In practice, assessing the impact of a model is extremely difficult. It is
hard to assess the extent to which the modeling process changed people’s mental

    lsIn very large models the number of simulations required to explore parameter space using a
simple Monte Carlo approach can be prohibitive. Various efficient sampling schemes such as Latin
hypercube designs can reduce the number of simulations required. Ford (1990) describes these
tools for sensitivity analysis of large models, with examples from the electric utility industry.
888   Part VI Model Testing


      models and beliefs. It is rare that clients adopt the recommendations of any model
      promptly or without modification. When new policies are implemented, it takes a
      long time for their effects to manifest. Many other variables and conditions change
      at the same time new policies are implemented, confounding attempts to attribute
      any results to the policies. Performance improvement following a study does not
      mean the model-based policies were responsible; the system may have improved
      for reasons unrelated to the modeling process. Likewise, deteriorating performance
      after policy implementation does not mean the model failed since the outcome
      could have been even worse without the new policies.
           The keys to successful assessment of a modeling intervention are (1) prospec-
      tive evaluation, (2) use of multiple data sources, and ( 3 ) , to the extent possible, ad-
      herence to proper experimental protocols. Rigorous follow-up research is essential
      to build a strong foundation for the refinement and wise use of the tools of system
      dynamics and systems thinking-a goal of academics and practitioners alike.
           First, modeling projects should be designed with evaluation in mind from the
      beginning. Prospective evaluations are more effective than retrospective studies.
      After the fact you may discover that the data you need were not collected, memo-
      ries are distorted by hindsight, and key actors have left the scene. Discuss with
      your clients how you will know if the project is successful as part of the initial
      problem definition phase. Resources for assessment should be allocated when bud-
      gets, staff, and time lines for the project are set.
           Second, modeling interventions can change people’s beliefs and attitudes, their
      behavior, formal organizational policies, and, of course, the actual performance of
      the system. You should measure change in all these dimensions to assess the extent
      to which any changes in performance can be attributed to the intervention. Often
      you will have to create instruments such as interview protocols and surveys to doc-
      ument people’s mental models, behavior, and changes in policies (see Doyle 1997).
           Third, to the extent possible, design your intervention as an experiment. While
      most organizational interventions cannot be carried out using the double-blind ran-
      domized trials required in the assessment of new medical treatments, you should
      use these techniques wherever possible. Create control and treatment groups. Look
      for opportunities to conduct natural experiments, for example, comparing the per-
      formance of the intervention to that of business units or companies that did not un-
      dertake the modeling process. Consider partnerships with academics and others
      who can serve as neutral observers to document the impact of your work.
           In practice, follow-up studies for any type of management innovation are all
      too rare. It is understandable that proper design and resources for evaluation and
      assessment suffer when a new project begins. Identifying potential partner organi-
      zations, negotiating entry, building trust, and working with the client team to un-
      derstand the business is difficult and demanding. Often, clients do not appreciate
      that follow-up research is not only for academic purposes but also benefits them
      directly. They are reluctant to provide the resources to support it or to permit basic
      protocols such as treatment and control groups and randomized assignment.
           Nevertheless, as a modeler it is in your best interest and the best interests of the
      clients to overcome these problems and design assessment into your projects from
      the start. Without rigorous follow-up research the efficacy of all management in-
      terventions remains the province of anecdote. Anecdotes are unreliable because
Chapter 21 Truth and Beauty: Validation and Model Testing                         889



they are not subject to independent confirmation, because people tend to highlight
their successes and hide their failures, because people often have a financial or rep-
utational stake in the success of their work, and because even apparently success-
ful interventions may have succeeded due to placebo effects or other factors
unrelated to the intervention. Without rigorous follow-up research it is difficult for
modelers and clients to learn which tools and processes work or how to improve
them. At best, the result is inefficiency; at worst it hurts the organization and the
people in it.

Example: Avoiding Proof by Anecdote
Cavaleri and Sterman (1997) evaluated the impact of a system dynamics interven-
tion designed to improve quality and performance in the claims processing unit of
a US insurance firm. The intervention, begun in the late 1980s, used tools includ-
ing group modeling, management flight simulators, and learning laboratories. The
intervention was widely cited as a successful application demonstrating the effi-
cacy of these systems thinking tools (see Senge 1990). Through a questionnaire,
interviews, and extensive review of company records we established that the inter-
vention did succeed in changing the mental models and behavior of key managers.
We found compelling evidence that the managers redesigned policies for hiring
and workload management in accordance with the recommendations arising from
the modeling process. However, because the original study was not designed with
evaluation in mind, it was impossible to find clear evidence that the intervention
improved business performance. There were too many confounding changes in the
environment. Data needed to test these plausible rival hypotheses were not col-
lected during the original project, weakening claims for project success. Failure to
document the impact of the project may also have hurt the company, which is no
longer using any of these tools.
    It is encouraging that an increasing number of system dynamics interventions
have been designed to facilitate evaluation from the start (see, e.g., Vennix 1996
and the papers in Vennix, Richardson, and Andersen 1997). Despite its difficulties
rigorous follow-up study is vital if the potential to learn about the efficacy of sys-
tems thinking in organizations is to be fully realized.


Model Testing
Apply the tests described above to the following models. The goal of your testing
is to identify problems in the models that render them unsuitable for their purposes.
If the purpose of the model is not made explicit by the documentation, then suggest
plausible purposes for which the model might be used and evaluate it relative to
each of these. Not all tests can be run on all models. For example, quantitative be-
havior reproduction tests cannot be carried out on an illustrative model that is not
calibrated to a particular case.

 1. The epidemic and innovation diffusion models described in chapter 9.
 2. The model of path dependence and market dominance described in
    chapter 10.
890         Part VI Model Testing


             3 . The market growth model described in chapter 15.
             4. The supply chain models described in chapters 17-19.
             5. The commodity model described in chapter 20.
             6. Models in the literature (many are cited in the references).



21.5   SUMMARY
           The word validation should be struck from the vocabulary of modelers. All mod-
           els are wrong, so no models are valid or verifiable in the sense of establishing their
           truth. The question facing clients and modelers is never whether a model is true but
           whether it is useful. The choice is never whether to use a model. The only choice
           is which model to use. Selecting the most appropriate model is always a value
           judgment to be made by reference to the purpose. Without a clear understanding of
           the purpose for which the model is to be used, it is impossible to determine
           whether you should use it as a basis for action.
                Models rarely fail because the modelers used the wrong regression technique
           or because the model didn’t fit the historical data well enough. Models fail because
           more basic questions about the suitability of the model to the purpose aren’t asked,
           because the model violates basic physical laws such as conservation of matter, be-
           cause a narrow boundary cut critical feedbacks, because the modelers kept the as-
           sumptions hidden from the clients, or because the modelers failed to include
           important stakeholders in the modeling process.
                To avoid such problems, whether as a modeler or model consumer, you must
           insist on the highest standards of documentation. Your models must be fully rep-
           licable and available for critical review. Use the documentation to assess the
           adequacy of the model boundary and the appropriateness of its underlying
           assumptions about the physical structure of the system and the decision-making
           behavior of the people acting within it. Consider extreme condition tests and sen-
           sitivity to alternative assumptions, including assumptions about model boundary
           and structure, not only sensitivity to variations in parameter values.
                Model testing is iterative and multidimensional and begins at the start of the
           project. Build into the budget and time line sufficient resources to assess the im-
           pact of the work and to document it fully so others can help you improve it.
                No one test is adequate. A wide range of tests helps you understand the ro-
           bustness and limitations of your models. These tests involve direct inspection of
           equations and simulations of the whole model, the assessment of historical fit, and
           behavior under extreme conditions.
                Use all types of data, both numerical and qualitative. Multiple data sources
           provide opportunities for triangulation and cross-checkmg.
                Test the robustness of your conclusions to uncertainty in your assumptions.
           While parametric sensitivity testing is important, model results are usually far
           more sensitive to assumptions about the model boundary, level of aggregation, and
           representation of decision making.
Chapter 21 Truth and Beauty: Validation and Model Testing                         891



     Test as you go. Testing is an integral part of the iterative process of modeling.
By continuously testing your assumptions and the sensitivity of results as you de-
velop the model you uncover important errors early, avoid costly rework, and gen-
erate insights throughout the project, thus involving your clients more deeply and
building their-and your-understanding of the problem and the nature of high
leverage policies.
     Open the modeling process to the widest range of people you can. Implemen-
tation success requires changing the clients’ mental models. To do so the clients
must become partners with you in the modeling process. Ultimately, your chances
of success are greatest when you work with your clients to find the limitations of
your models, mental and formal, then work together to correct them. In this fash-
ion you and your clients gradually develop a deep understanding of the system and
the confidence to use that understanding to take action.
     Design assessment into your work from the start so you can determine both
the extent to which you meet your goals and how you can improve the process
in the future. Work with your clients to collect data that can reveal how your work
affected the beliefs, attitudes, and behavior of the people in the system, along with
changes in system performance. Track the impact of your work with long-term
follow-up studies. A careful testing and assessment process helps you and your
clients improve your ability to think systemically in every aspect of your lives, not
just in one project.

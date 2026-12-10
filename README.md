# ENGR315-project-mega-millions
Our project analyzes the Mega-Millions.csv file with winning mega million numbers, date the number was pulled, mega ball, and the multiplier associated with each winning number combination. We are here to figure out any correlations with the questions we want answers for using our knowledge and skills gained in our ENGR 315 class.

Project Title: Do the Mega Millions winning numbers have a suspicious correlation

Team Name: Millionaires

Contributors: Jack Economou, Bryce Jennings, and Dilan Guox

Project Proposal: https://docs.google.com/document/d/1Oa5nu9hhir19RyfWEjhY_dfuXs7Q-lc3UZgoOKyJyzc/edit?usp=sharing

Project Presentation: https://docs.google.com/presentation/d/1msqK-U9Koxw0gNfL0ATb6lbqmxWAWWD6XhC1Cn97y9A/edit?usp=sharing

Objective and Motivation:
We are using the winning mega millions dataset from data.gov there is a .csv file that has a winning numbers, multiplier, date, and megaball columns for our analysis.
  Questions we are asking and solving
  1. Is there an even distribution between mega ball numbers drawn?
  2. Is there a significant difference in the average sum of the 5 main winning numbers between tuesday and friday drawings?
  3. What is the longest gap (measured in number of consecutive draws) that any individual Multiplier number has gone without being drawn?

Implementation Details:

Question 1 will be answered using a chi-squared test

Question 2 will be answered using a two sample t-test

Question 3 will be answered by sorting and using indices.

Results:

Question 1 (populated later):

In question 2, Tuesday Average should be 159.14 and Friday Avergae should be 160.77. Also, t should equal = -.930, p = 0.3523.

Question 3 (populated later):

Conclusions:

Question 1 (populated later):


Question 2:
As a result of Tuesday's and Friday's averages being so close together there is no significant difference, so sig_diff returns False when we run the program, and we can conclude that the winning numbers are being pulled fairly.


Question 3 (populated later):

Reflections:
- (Jack): I feel like the process was fair and relatively pretty simple and easy to follow. I was surprised by the workload, the workload was a lot less than I thought it was going to be which is great, making this a team project was definitely the right approach. From the questions that we asked I learned that the mega ball numbers are not pulled evenly and that the winning numbers are being fairly pulled which is expected but because mega million jackpots reach values in the hundreds of millions its worth asking these questions. If I did this all over again, I would make sure my code works a little earlier before the slideshow is due, although mine did work when I tested it the day of the presentation was due; I ran into a serious risk in doing so. Completing this project makes me feel like Ive learned something totally new and out of my comfort zone, in other words I feel confident in my abilities to use python to complete statistical tests. My work habits for this class specifically definitely improved by making sure the assignments were in early rather than late. This project was set up very appropriately and fair for everyone in their groups by making sure we used statistical tests that we learned in class. 

References/Source Files:
Mega-Millions.csv and data.gov

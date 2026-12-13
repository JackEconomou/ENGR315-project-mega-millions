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


Program Execution per question:

Before any question is answered the program must load in the libraries that will be useful within its execution by using the import functon.
The program uses the numpy, pandas, and the matplot libraries alongside the scipy.stats python module. After the libraries are imported the 
file that we will be analyzing must be called into the program file with its "file_path". Because the file resides within the repo folder
it can be called directly using its name "Mega-Millions.csv". "Mega-Millions.csv" gets read by the "read_csv" function from the pandas library 
so the data within the csv (Comma Separated Vallues) file can be analyzed as "dataframe" to answer our questions.

Question 1: Is there an even distiribution of Mega Ball numbers drawn within the entire dataset?

Genrally speaking, the program tackles the question from two angles: using an independent t-test comparing every Mega Ball number to the datum of the number 1, and by performing and plotting a Chi^2 test.

The section starts by defining itself as "dist_mb_numb" and pulling in the read dataset "dataframe" for analysis. The data is then sorted into numerical order and cleaned up (any accidental zero wntries) using the sorted and dropna python functions. An empty list called "Drawn" is then made which will later be filled with the information for how many times a number was drawn and a comparison number is set. The comparison number specifies which Mega Ball number will act as our 'datum' in the indepent t-tests later on. The program goes through its first for loop that counts the amount of times that the Mega Ball number '1' was pulled, which is our comparison number.

Next the program sets another empty list called "Findings" and sets the alpha for our independent t-tests (0.05). It follows with the second for loop that performs the independent t-test, looping through for the amount of Mega Ball numbers (52) in the sorted list of draws. This for loop tracks the other Mega Ball numbers, how many times their drawn, and the independent t-test comparing the other number to 1. Then the program checks if the p-value of the t-test is "Null_or_Not" (rejected/ accepted) and marks it with a 0 or 1. Then a list is built and appended to "Findings" containing the given Mega Ball number, Number of times it was drawn, the difference in draws between the number and the comparison number, the p-value, the t-stat, and the hypothesis result. The appended list is then read and split into the rejected and accepted p-values.

Finally the section of the program perfroms a chi^2 test and plots the megaball numbers against their expected average pulls. It pulls from the recently appended "Findings" the Mega Ball number and the amount of times it was drawn. It then gathers the expected average and number of times drawn to be used for the chi2 test. The test is then performed with its chi and p stats printed within the terminal. Finishing up, the code makes a bar plot of the Mega Balls and the amount of times they were drawn with a line around 49, marking what woudl be an even amount of pulls for our given data.

Question 2 will be answered using a two sample t-test

Question 3 will be answered by sorting and using indices.

Results:

Q1: 
Within the terminal, there are two "tables" containg the numbers that were considered significantly different than 1 (the rejected null hypothesis') and the numbers considered relatively similar to 1 (accepted null hypothesis'). 
- 16 Number similar to 1
- 36 Number significantly different than 1
The bar graph shows a big drop in times a number was pulled around number 26. And the chi2 test shows a p-value of <<0.05. 

Q2: 
In question 2, Tuesday Average should be 159.14 and Friday Avergae should be 160.77. Also, t should equal = -.930, p = 0.3523.

Question 3 (populated later):

Conclusions:

Question 1:
The given dataset shows that the Mega Ball numbers that are pulled are not evenly distributed. We had later discovered that the rules of the Mega Ball had changed twice, shrinking the range of the Mega Ball number from >50 to <25 from 2002 to 2017. This explains the sudden drop in amount of times a number above 25 is pulled and why there's a doubling of the  


Question 2:
As a result of Tuesday's and Friday's averages being so close together there is no significant difference, so sig_diff returns False when we run the program, and we can conclude that the winning numbers are being pulled fairly.


Question 3 (populated later):

Reflections:
- (Jack): I feel like the process was fair and relatively pretty simple and easy to follow. I was surprised by the workload, the workload was a lot less than I thought it was going to be which is great, making this a team project was definitely the right approach. From the questions that we asked I learned that the mega ball numbers are not pulled evenly and that the winning numbers are being fairly pulled which is expected but because mega million jackpots reach values in the hundreds of millions its worth asking these questions. If I did this all over again, I would make sure my code works a little earlier before the slideshow is due, although mine did work when I tested it the day of the presentation was due; I ran into a serious risk in doing so. Completing this project makes me feel like Ive learned something totally new and out of my comfort zone, in other words I feel confident in my abilities to use python to complete statistical tests. My work habits for this class specifically definitely improved by making sure the assignments were in early rather than late. This project was set up very appropriately and fair for everyone in their groups by making sure we used statistical tests that we learned in class. 

- (Bryce): I feel s as the project went decently. The work load would have been easy to manage given the amount of time from when the project was introduced to when it was due. I did not manage my time as wisely as I'd hope. I do wish that there was a deeper focus on the statistical analysis aspect in class since it's a heavy part of the project and because we're not required to take a statistcal course in the larger engineering program. I had learned that our data set had striking changes in the abll numbers due to rule changes. This really affected how our data was analyzed. If we were to perform the analysis again it would be best to take those changes into account. Making sure the data is an accurate representation for the lottery of the given time frame. 

References/Source Files:
Mega-Millions.csv and data.gov

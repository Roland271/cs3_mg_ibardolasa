### 

### **Annex C**

**Code Quality Assessment Worksheet**

**Section: \_\_\_\_\_\_\_\_\_\_\_\_\_\_Magnesium\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_	Score:\_\_\_\_\_\_\_\_\_\_\_\_**  
**C\# / Name:\_\_\_ Ibardolasa(8)\_\_\_\_\_\_\_\_\_\_               Date: \_\_\_\_\_\_\_\_\_\_\_\_\_**

**Instructions:**

**The problem: Search for a Number in a Sorted List**

**For example: Both algorithms could search:**   
numbers \= \[5, 12, 18, 23, 31, 47, 56, 68, 74, 90\]  
target \= 47

| Implementation 1 | Implementation 2 |
| ----- | ----- |
| def linear\_search(numbers, target):    *for* i *in* range(len(numbers)):        *if* numbers\[i\] \== target:            *return* i    *return* \-1   | def binary\_search(numbers, target):    low \= 0    high \= len(numbers) \- 1     *while* low \<= high:        middle \= (low \+ high) // 2         *if* numbers\[middle\] \== target:            *return* middle        *elif* numbers\[middle\] \< target:            low \= middle \+ 1        *else*:            high \= middle \- 1     *return* \-1   |

## 

## 

## 

## 

## **Questions with Checklists**

### **1\. Efficiency**

Which algorithm is faster when the list of numbers is very large? Why?

Implementation 2\. The algorithm may need to check tens to hundreds of numbers to find its target number, implementation 1 uses a for loop which means it would only be fast when the target number while implementation 2 starts from the middle and deducts if the list whether the target number is more or less than the middle value.

**Checklist to guide your answer:**

| Implementation 1 | Implementation 2 |
| ----- | ----- |
| ~~How many elements might the algorithm need to check? Does the algorithm reduce the search area as it runs? Does the algorithm still work efficiently with a very large list?~~ | ~~How many elements might the algorithm need to check? Does the algorithm reduce the search area as it runs? Does the algorithm still work efficiently with a very large list?~~ |

**2\. Readability**

Which algorithm is easier to understand at first glance? What makes it clearer?

Implementation 1 is easier to understand. It uses very simple logic checking each variable one by one using a for loop. While implementation 2 uses a more complex algorithm and logic, even so both algorithms have concise code and understandable variable names.

**Checklist to guide your answer:**

| Implementation 1 | Implementation 2 |
| ----- | ----- |
| ~~How meaningful are the variable names? How simple is the logic? How concise is the code? How easy is it to follow the search process?~~ | ~~How meaningful are the variable names? How simple is the logic? How concise is the code? How easy is it to follow the search process?~~ |

### 

### **3\. Maintainability**

If you had to modify the program, such as changing what happens when the target is found, which algorithm would be easier to update? Why?

Implementation 1\. It has a way more straightforward structure having only a for loop it would be easier to add more to the code with less of a possibility of errors, unlike implementation 2 where it has a more complex code and would be more prone to error if modified.

**Checklist to guide your answer:**

| Implementation 1 | Implementation 2 |
| ----- | ----- |
| ~~Is the structure straightforward? Would adding new steps break the code easily? Is there less chance of errors when updating?~~ | Is the structure straightforward? Would adding new steps break the code easily? Is there less chance of errors when updating? |

### 

### **4\. Testability**

Which algorithm is easier to test with different inputs? Why?

Implementation 1 can quickly search through smaller lists having a linear approach but it needs to check through each variable, this means that it would be slower when given longer lists while implementation 2 has fewer conditions to check. Although both algorithms have a clear and predictable output.

**Checklist to guide your answer:**

| Implementation 1 | Implementation 2 |
| ----- | ----- |
| ~~Can you test with small lists easily? Does the algorithm have fewer conditions to check? Is the output predictable and clear?~~ | Can you test with small lists easily? Does the algorithm have fewer conditions to check? Is the output predictable and clear? |

### **5\. Reliability and Input Validation**

What should the algorithm check to avoid errors when receiving input from a user?

The algorithm should check if the list is empty or has invalid inputs or other index errors. It should be able to sort out the list and if there is an index error it should be able to end the algorithm without crashing.

**Checklist to guide your answer:**

| Implementation 1 | Implementation 2 |
| ----- | ----- |
| ~~Does the algorithm check if the list is empty? Does it handle invalid inputs (like letters instead of numbers)? Does it avoid crashing when inputs are unusual? Does it check that the list is sorted before using Linear Search?~~ | ~~Does the algorithm check if the list is empty? Does it handle invalid inputs (like letters instead of numbers)? Does it avoid crashing when inputs are unusual? Does it check that the list is sorted before using Binary Search?~~ |

### 

### **6\. Final Answer**

Based on your answers from 1 to 5, Which algorithm would you choose for this problem, and under what conditions would the other algorithm be more suitable? Summarize your answer.

Implementation 2\. Since for this specific problem, longer lists that are organized from least to greatest, it does a more efficient job in searching for the target number. But for other situations, like shorter lists, implementation 1 may be more efficient.
"""
Project 5
Group Members: 
    Sarah Burtenshaw
    Luke Anderson
    Spencer Rohwer
    Taylor Hodson    
"""

""" 
Dynamic Programming
- Breaks big problems into smaller overlapping subproblems
- Solves each subproblem once
- Reuses stored results to build up to the final answer
- Turns exponential time problems into polynomial problems

Sequence Alignment Example
X = "CAT"
Y = "CART"

    -   C   A   R   T  → X
-  [ ] [ ] [ ] [ ] [ ]
C  [ ] [ ] [ ] [ ] [ ]
A  [ ] [ ] [ ] [ ] [ ]
T  [ ] [ ] [ ] [ ] [ ] ← Best score
↓
Y

C A T -
C A R T

C matches C ✅
A matches A ✅
T doesn't match R ❌ 
We will need to add a gap (-) after T account for the extra T in CART

C A - T
C A R T
C matches C ✅
A matches A ✅
Gap (-) doesn't match R (This will costs us)
T matches T ✅

Why this algorithm matters?
1. DNA/Biology --> Comparing genetic sequences (or find criminals 🕵️‍♀️)
2. Spell Checking (My favorite feature since I spell things wrong all the time)
3. File Comparison --> When you see diff between two versions of a file

Time Complexity: O(row x column)
Space Complexity: O(row x column)
    Reasons for both
    - Dynamic Programming Table: O(row x column) ← Winner winner chicken dinner
    - Input sequences: O(row x column)
    - Aligned sequences: O(row x column)
    - Variables: O(1)  

Example:
    - DNA Sequences are 100 million base pairs long which means the table
    size would have to be 100 million x 100 million which equals 10^16 cells! 😱

"""

# Lets read this file!!
def read_text_file():
    file_path = "sequence.txt"
    try:
        with open(file_path, 'r') as file:
            lines = file.readlines()
            
            # Parse line 1: Gap cost and mismatch cost
            costs = lines[1].strip().split()
            gap_cost = int(costs[0])
            mismatch_cost = int(costs[1])
            
            # Parse line 2: X Sequence
            X = lines[2].strip()
            
            # Parse line 3: Y Sequence
            Y = lines[3].strip()
            
        return gap_cost, mismatch_cost, X, Y
            
    except FileNotFoundError:
        print(f"Error: The file {file_path} not found")
    except Exception as e:
        print(f"Error has occurred {e}")


def sequence_alignment(X, Y, gap_cost, mismatch_cost):
    """
    X = "ATC" 
    Y = "GC"  
    ----------------------Step 1----------------------------------------
    row = len(X)      # row = 3
    column = len(Y)   # column = 2
    sequence_alignment_table = [[0 for j in range(len(Y) + 1)] for i in range(len(X) + 1)]
    
           j=0   j=1   j=2
            -     G     C
    - i=0 [  0] [  0] [  0]
    A i=1 [  0] [  0] [  0]  
    T i=2 [  0] [  0] [  0]
    C i=3 [  0] [  0] [  0]
    
    ------------------------------Step 2---------------------------------------
    j=1: sequence_alignment_table[0][1] = sequence_alignment_table[0][0] - 4 = 0 - 4 = -4
    j=2: sequence_alignment_table[0][2] = sequence_alignment_table[0][1] - 4 = -4 - 4 = -8
    Why: Aligning empty X ("") with "G" needs 1 gap, with "GC" needs 2 gaps
    
            j=0   j=1   j=2
             -     G     C
    - i=0 [  0]←[ -4]←[ -8]  ← First row filled
    A i=1 [  0] [  0] [  0]  
    T i=2 [  0] [  0] [  0]
    C i=3 [  0] [  0] [  0]
    
    
    ------------------------Step 3----------------------------------------------
    for i in range(1, row + 1):
    sequence_alignment_table[i][0] = sequence_alignment_table[i - 1][0] - gap_cost
    
    What happens:
        i=1: sequence_alignment_table[1][0] = sequence_alignment_table[0][0] - 4 = 0 - 4 = -4
        i=2: sequence_alignment_table[2][0] = sequence_alignment_table[1][0] - 4 = -4 - 4 = -8
        i=3: sequence_alignment_table[3][0] = sequence_alignment_table[2][0] - 4 = -8 - 4 = -12
    
            j=0   j=1   j=2
             -     G     C
    - i=0 [  0]←[ -4]←[ -8]
            ↑ 
    A i=1 [ -4] [  0] [  0]
            ↑  
    T i=2 [ -8] [  0] [  0]
            ↑
    C i=3 [-12] [  0] [  0]
            ↑
    First column filled!
    
    ------------------------Step 4------------------------------------------------
    i=1, j=1 → Step 1
    i=1, j=2 → Step 2

            Step 1
    # Check if X[i-1] == Y[j-1]
        if X[0] == Y[0]:  # 'A' == 'G'? NO
            match = sequence_alignment_table[0][0]  # Would be 0 if they matched
        else:
            match = sequence_alignment_table[0][0] - mismatch_cost  # 0 - 5 = -5
        
    Option 1 (diagonal/mismatch): -5
        gap_in_Y = sequence_alignment_table[0][1] - gap_cost  # -4 - 4 = -8 ➝ Step 1
        
    Option 2 (from above/gap in Y): -8
        gap_in_X = sequence_alignment_table[1][0] - gap_cost  # -4 - 4 = -8 ➝ Step 1 
        
    Option 3 (from left/gap in X): -8
        sequence_alignment_table[1][1] = max(-5, -8, -8)  # = -5 ➝ Step 1     
    
            Step 2
    # Check if X[0] == Y[1]
        if X[0] == Y[1]:  # 'A' == 'C'? NO
            match = sequence_alignment_table[0][1]
        else:
            match = sequence_alignment_table[0][1] - mismatch_cost  # -4 - 5 = -9
    
    Option 1 (mismatch): -9     
        gap_in_Y = sequence_alignment_table[0][2] - gap_cost  # -8 - 4 = -12 ➝ Step 2
    
    Option 2 (gap in Y): -12
        gap_in_X = sequence_alignment_table[1][1] - gap_cost  # -5 - 4 = -9 ➝ Step 2
    
    Option 3 (gap in X): -9
        sequence_alignment_table[1][2] = max(-9, -12, -9)  # = -9 ➝ Step 2
   
            j=0   j=1   j=2
             -     G     C
    - i=0 [  0]←[ -4]←[ -8]
            ↑  ↖︎     ↖︎             Step 1                      Step 2
    A i=1 [ -4] [ -5] [ -9] ← Filled [1][1] with -5. Then we will [1][2] with -9
            ↑
    T i=2 [ -8] [  0] [  0]   
            ↑
    C i=3 [-12] [  0] [  0]   
   -----------------------------------Step 5-----------------------------------------
   i=2, j=1 → Step 1
   i=2, j=2 → Step 2

            Step 1
    # Check if X[1] == Y[0]
    if X[1] == Y[0]:  # 'T' == 'G'? NO
        match = sequence_alignment_table[1][0]
    else:
        match = sequence_alignment_table[1][0] - mismatch_cost  # -4 - 5 = -9

    Option 1 (mismatch): -9
        gap_in_Y = sequence_alignment_table[1][1] - gap_cost  # -5 - 4 = -9 ➝ Step 1 
    
    Option 2 (gap in Y): -9
        gap_in_X = sequence_alignment_table[2][0] - gap_cost  # -8 - 4 = -12 ➝ Step 1
            
    Option 3 (gap in X): -12
        sequence_alignment_table[2][1] = max(-9, -9, -12)  # = -9 ➝ Step 1
        
            Step 2
    # Check if X[1] == Y[1]
    if X[1] == Y[1]:  # 'T' == 'C'? NO
        match = sequence_alignment_table[1][1]
    else:
        match = sequence_alignment_table[1][1] - mismatch_cost  # -5 - 5 = -10
        
    Option 1 (mismatch): -10    
        gap_in_Y = sequence_alignment_table[1][2] - gap_cost  # -9 - 4 = -13 ➝ Step 2
    
    Option 2 (gap in Y): -13
        gap_in_X = sequence_alignment_table[2][1] - gap_cost  # -9 - 4 = -13 ➝ Step 2
    
    Option 3 (gap in X): -13
        sequence_alignment_table[2][2] = max(-10, -13, -13)  # = -10 ➝ Step 2
   
            j=0   j=1   j=2
             -     G     C
    - i=0 [  0]←[ -4]←[ -8]
            ↑  ↖︎     ↖︎           
    A i=1 [ -4] [ -5] [ -9] 
            ↑   ↖︎    ↖︎              Step 1                      Step 2
    T i=2 [ -8] [ -9] [-10] ← Filled [2][1] with -9. Then we will [2][2] with -10  
            ↑
    C i=3 [-12] [  0] [  0]           
    ------------------------------------Step 6------------------------------------------
    i=3, j=1 ➝ Step 1
    i=3, j=2 ➝ Step 2

            Step 1
    # Check if X[2] == Y[0]
        if X[2] == Y[0]:  # 'C' == 'G'? NO
            match = sequence_alignment_table[2][0]
        else:
            match = sequence_alignment_table[2][0] - mismatch_cost  # -8 - 5 = -13
    
    Option 1 (mismatch): -13
        gap_in_Y = sequence_alignment_table[2][1] - gap_cost  # -9 - 4 = -13 ➝ Step 1
    
    Option 2 (gap in Y): -13
        gap_in_X = sequence_alignment_table[3][0] - gap_cost  # -12 - 4 = -16 ➝ Step 1
        
    Option 3 (gap in X): -16
        sequence_alignment_table[3][1] = max(-13, -13, -16)  # = -13 ➝ Step 1        
    
            Step 2
    # Check if X[2] == Y[1]
        if X[2] == Y[1]:  # 'C' == 'C'? YES! ✓
            match = sequence_alignment_table[2][1]  # -9 (no penalty added!)
        else:
            match = sequence_alignment_table[2][1] - mismatch_cost        
        
    Option 1 (MATCH!): -9 (no penalty for matching!)
        gap_in_Y = sequence_alignment_table[2][2] - gap_cost  # -10 - 4 = -14 ➝ Step 2
    
    Option 2 (gap in Y): -14
        gap_in_X = sequence_alignment_table[3][1] - gap_cost  # -13 - 4 = -17 ➝ Step 2
    
    Option 3 (gap in X): -17
        sequence_alignment_table[3][2] = max(-9, -14, -17)  # = -9 ➝ Step 2
    
            j=0   j=1   j=2
             -     G     C
    - i=0 [  0]←[ -4]←[ -8]
            ↑  ↖︎     ↖︎           
    A i=1 [ -4] [ -5] [ -9] 
            ↑   ↖︎    ↖︎            
    T i=2 [ -8] [ -9] [-10]  
            ↑   ↖︎    ↖︎              Step 1                      Step 2
    C i=3 [-12] [-13] [ -9] ← Filled [3][1] with -13. Then we will [3][2] with -9 
          
    ------------------------Step 7----------------------------------------------------
    Returns: The entire 4x3 table The optimal alignment score: sequence_alignment_table[3][2] = -9
            j=0   j=1   j=2
            -     G     C
    - i=0 [  0] [ -4] [ -8]
    A i=1 [ -4] [ -5] [ -9]
    T i=2 [ -8] [ -9] [-10]
    C i=3 [-12] [-13] [ -9]  ← Bottom-right = optimal score
    ----------------------------------------------------------------------------------
    """
    # 2D table
    row = len(X) # i belongs to row
    column = len(Y) # j belongs to column
    sequence_alignment_table = [[0 for j in range(len(Y) + 1)] for i in range(len(X) + 1)]
    
    # Row --> all of the gaps in X
    for j in range(1, column + 1):
        sequence_alignment_table[0][j] = sequence_alignment_table[0][j - 1] - gap_cost
    
    # Column --> all of the gaps in Y
    for i in range(1, row + 1):
        sequence_alignment_table[i][0] = sequence_alignment_table[i - 1][0] - gap_cost    
    
    for i in range(1, row + 1):
        for j in range(1, column + 1):
            # Option 1: Match or mismatch?
            if X[i - 1] == Y[j - 1]:
                match = sequence_alignment_table[i - 1][j - 1] # If the characters match, no penalty
            else:
                match = sequence_alignment_table[i - 1][j - 1] - mismatch_cost # Mismatch penalty
                
            # Option 2: Gap in Y --> Skip character in X
            gap_in_Y = sequence_alignment_table[i - 1][j] - gap_cost
            
            # Option 3: Gap in X --> Skip character in Y
            gap_in_X = sequence_alignment_table[i][j - 1] - gap_cost
            
            # Pick the best score
            # max() is being used to get the least penalty 
            # example: min(-5, -20, -10) = -20 --> bad!
            # example: max(-5, -20, -10) = -5 --> good!
            sequence_alignment_table[i][j] = max(match, gap_in_Y, gap_in_X)
            
    return sequence_alignment_table
    

def reconstruction_alignment(X, Y, sequence_alignment_table, gap_cost, mismatch_cost):
    """ 
    X = "ATC" (length 3)
    Y = "GC" (length 2)
    gap_cost = 4
    mismatch_cost = 5
    The completed Dynamic Programming table from sequence_alignment() 
    
           j=0   j=1   j=2
            -     G     C
    - i=0 [  0]←[ -4]←[ -8]
            ↑  ↖︎     ↖︎           
    A i=1 [ -4] [ -5] [ -9] 
            ↑   ↖︎    ↖︎            
    T i=2 [ -8] [ -9] [-10]  
            ↑   ↖︎    ↖︎              
    C i=3 [-12] [-13] [ -9] ← We start here!
       
    We start with two empty strings, we will build these as we trace backwards
        aligned_X = ""
        aligned_Y = ""       
---------------------------------------------------------------------------------        
Start from the bottom right
    i = len(X)  # i = 3
    j = len(Y)  # j = 2  

           j=0   j=1   j=2
            -     G     C
    - i=0 [  0]←[ -4]←[ -8]
                      
    A i=1 [ -4] [ -5] [ -9] 
                                
    T i=2 [ -8] [ -9] [-10]  
                     ↖︎   ↑           
    C i=3 [-12] [-13]←[ -9] ← Start i=3, j=2

Position [3, 2]    
1. while i > 0 or j > 0: ➝ Condition check: 3 > 0 or 2 > 0 → TRUE, so enter loop 
    2. if i > 0 and j > 0:  # 3 > 0 and 2 > 0? YES

    if X[i - 1] == Y[j - 1]:  # X[2] == Y[1]? → 'C' == 'C'? YES! ✓
        match = sequence_alignment_table[i - 1][j - 1]  # sequence_alignment_table[2][1] = -9
    else:
        match = sequence_alignment_table[i - 1][j - 1] - mismatch_cost
    
Compare X[2]='C' with Y[1]='C'
They MATCH! ✓
match = -9 (no penalty added)   

Calculate Gap Options
    gap_in_Y = sequence_alignment_table[i - 1][j] - gap_cost  # sequence_alignment_table[2][2] - 4 = -10 - 4 = -14
    gap_in_X = sequence_alignment_table[i][j - 1] - gap_cost  # sequence_alignment_table[3][1] - 4 = -13 - 4 = -17

What happens:
    gap_in_Y = -14 (if we came from above)
    gap_in_X = -17 (if we came from left)

Three options:
    Diagonal (match): -9 ✓
    From above (gap_in_Y): -14
    From left (gap_in_X): -17   

if sequence_alignment_table[i][j] == match:  # -9 == -9? YES! ✓
    # We came from a diagonal (Match or Mismatch?)
    aligned_X = X[i - 1] + aligned_X  # 'C' + "" = "C"
    aligned_Y = Y[j - 1] + aligned_Y  # 'C' + "" = "C"
    i -= 1  # i = 2
    j -= 1  # j = 1
    
What happens:
    sequence_alignment_table[3][2] = -9 matches our match value of -9
    We came from the DIAGONAL!
    Add X[2]='C' to front of aligned_X → "C"
    Add Y[1]='C' to front of aligned_Y → "C"
    Move diagonally: i=2, j=1
    
State after iteration 1:
    aligned_X = "C"
    aligned_Y = "C"
    i = 2, j = 1                 
----------------------------------------------------------------------------------- 
         j=0   j=1   j=2
          -     G     C
  - i=0 [  0] [ -4] [ -8]
  A i=1 [ -4] [ -5] [ -9]
  T i=2 [ -8] [ -9] [-10]
                ↑↑  ↖︎
            NOW HERE  ↖
  C i=3 [-12] [-13] [ -9]  ← Start position

Position [2, 1]  
1. while i > 0 or j > 0:  # 2 > 0 or 1 > 0? TRUE → if i > 0 and j > 0:  # 2 > 0 and 1 > 0? YES
    2. if X[i - 1] == Y[j - 1]:  # X[1] == Y[0]? → 'T' == 'G'? NO
            match = sequence_alignment_table[i - 1][j - 1]
        else:
            match = sequence_alignment_table[i - 1][j - 1] - mismatch_cost  # sequence_alignment_table[1][0] - 5 = -4 - 5 = -9

Compare X[1]='T' with Y[0]='G'
They DON'T match
match = -9 (mismatch penalty)

Calculate Gap Options
    gap_in_Y = sequence_alignment_table[i - 1][j] - gap_cost  # sequence_alignment_table[1][1] - 4 = -5 - 4 = -9
    gap_in_X = sequence_alignment_table[i][j - 1] - gap_cost  # sequence_alignment_table[2][0] - 4 = -8 - 4 = -12  
    
    gap_in_Y = -9 (from above)
    gap_in_X = -12 (from left)
    
Three options:
    Diagonal (mismatch): -9 ✓
    From above (gap_in_Y): -9 ✓ (TIE!)
    From left (gap_in_X): -12    
    
Determine Direction (TIE - Diagonal Wins!)
    if sequence_alignment_table[i][j] == match:  # -9 == -9? YES! ✓
        # We came from a diagonal (Match or Mismatch?)
        aligned_X = X[i - 1] + aligned_X  # 'T' + "C" = "TC"
        aligned_Y = Y[j - 1] + aligned_Y  # 'G' + "C" = "GC"
        i -= 1  # i = 1
        j -= 1  # j = 0  

What happens:
    sequence_alignment_table[2][1] = -9 matches BOTH match and gap_in_Y (TIE!)
    But we check match FIRST in the if-elif-else
    Diagonal wins the tie!
    Add X[1]='T' to front → "TC"
    Add Y[0]='G' to front → "GC"
    Move diagonally: i=1, j=0
    
State after iteration 2:
    aligned_X = "TC"
    aligned_Y = "GC"
    i = 1, j = 0                    
-----------------------------------------------------------------------------------

         j=0   j=1   j=2
          -     G     C
  - i=0 [  0] [ -4] [ -8]
          ↑
  A i=1 [ -4] [ -5] [ -9]
          ↑↑  ↖︎  ↑    ↑  
     NOW HERE  ↖︎ ↑    ↑
  T i=2 [ -8]←[ -9] [-10]
                   ↖ ↑
  C i=3 [-12] [-13]←[ -9]

Position [1, 0]
    while i > 0 or j > 0:  # 1 > 0 or 0 > 0? TRUE (i > 0)  
        if i > 0 and j > 0:  # 1 > 0 and 0 > 0? NO (j is 0!)

    elif i > 0:  # 1 > 0? YES
        # Only X has characters left --> gaps in Y
        aligned_X = X[i - 1] + aligned_X  # 'A' + "TC" = "ATC"
        aligned_Y = "-" + aligned_Y       # '-' + "GC" = "-GC"
        i -= 1  # i = 0    
        
What happens:
    j is already 0 (no more Y characters)
    But X still has character 'A' at position 0
    Add X[0]='A' to aligned_X → "ATC"
    Add gap '-' to aligned_Y → "-GC"
    Move up: i=0
    
State after iteration 3:
    aligned_X = "ATC"
    aligned_Y = "-GC"
    i = 0, j = 0        
-----------------------------------------------------------------------------------
         j=0   j=1   j=2
          -     G     C
  - i=0 [  0] [ -4] [ -8]
          ↑↑  
        NOW HERE
  A i=1 [ -4] [ -5] [ -9]
              ↖︎  ↑    ↑  
  T i=2 [ -8]←[ -9] [-10]
                   ↖ ↑
  C i=3 [-12] [-13]←[ -9]

Position [0, 0] - LOOP EXITS
    while i > 0 or j > 0:  # 0 > 0 or 0 > 0? FALSE!

return aligned_X, aligned_Y

Returns:
    aligned_X = "ATC"
    aligned_Y = "-GC"   
    
Final Results
X: A T C
   | | |
Y: - G C   

Position 0: 'A' aligns with gap '-' → gap penalty (-4)
Position 1: 'T' aligns with 'G' → mismatch penalty (-5)
Position 2: 'C' aligns with 'C' → match! (0 penalty)
Total score: -4 + (-5) + 0 = -9 ✓ (matches sequence_alignment_table[3][2]!)  
------------------------------------------------------------------------------------------------------
                                    Summary of Each Step

Iteration |	Position | [i,j] X char	Y char |       Decision     | Action  |	aligned_X	aligned_Y
Start	  |  [3,2]	 |       -	    -	   |    -	            |   -	  |  ""	          ""
1	      |  [3,2]	 |       C	    C	   | Match (diagonal)	| Add C,C |	"C"	          "C"
2	      |  [2,1]	 |       T	    G	   | Mismatch (diagonal)| Add T,G |	"TC"	      "GC"
3	      |  [1,0]	 |       A	    -	   | Gap in Y (up)      | Add A,- |	"ATC"	      "-GC"
End	      |  [0,0]	 |       -	    -      | Stop	            | Return  |	"ATC"	      "-GC"
-------------------------------------------------------------------------------------------------------        
    """
    
    aligned_X = ""
    aligned_Y = ""
    
    i = len(X)
    j = len(Y)
    
    # Now we need to go back from the bottom right to the top left
    while i > 0 or j > 0:
        if i > 0 and j > 0:
            
            # Now we calculate the three previous possible scores
            if X[i - 1] == Y[j - 1]:
                match = sequence_alignment_table[i - 1][j - 1]
            else:
                match = sequence_alignment_table[i - 1][j - 1] - mismatch_cost
            
            gap_in_Y = sequence_alignment_table[i - 1][j] - gap_cost # above value - gap cost   
            gap_in_X = sequence_alignment_table[i][j - 1] - gap_cost # left value - gap cost
            
            # Determine which direction we came from
            if sequence_alignment_table[i][j] == match: #------|
                # We came from a diagonal (Match or Mismatch?) | 
                aligned_X = X[i - 1] + aligned_X           #   |   
                aligned_Y = Y[j - 1] + aligned_Y           #   |
                i -= 1            #                            |
                j -= 1            #                            |
            elif sequence_alignment_table[i][j] == gap_in_Y: # |
                # Came from above --> gap in Y                 |
                aligned_X = X[i - 1] + aligned_X #             |  
                aligned_Y = "-" + aligned_Y #                  |     
                i -= 1 #                                       |→ Calculates for ties 
            elif sequence_alignment_table[i][j] == gap_in_X: # |
                # Came from the left --> gap in X              |   
                aligned_X = "-" + aligned_X  #                 |
                aligned_Y = Y[j - 1] + aligned_Y #             |   
                j -= 1 #.                                      |
            else:#                                             |
                raise ValueError("Logic Error") #              |
            #--------------------------------------------------|
        elif i > 0:
            # Only X has characters left --> gaps in Y
            aligned_X = X[i - 1] + aligned_X
            aligned_Y = "-" + aligned_Y
            i -= 1
        else:
            # Only Y has characters left
            aligned_X = "-" + aligned_X
            aligned_Y = Y[j - 1] + aligned_Y
            j -= 1
                
    return aligned_X, aligned_Y    
            
def main():
    gap_cost, mismatch_cost, X, Y = read_text_file()
    table = sequence_alignment(X, Y, gap_cost, mismatch_cost)
    
    # Optimal score is in the bottom right corner
    optimal_score = table[len(X)][len(Y)]
    print(f"| Optimal alignment score: {optimal_score} {" " * 137} |")

    # Reconstruct and then the alignment
    aligned_X, aligned_Y = reconstruction_alignment(X, Y, table, gap_cost, mismatch_cost)
    
    print("=" * 171)
    print("|" + " " * 169 + "|")
    print(f"| Aligned X: {aligned_X} |")
    print("|" + " " * 169 + "|")
    print(f"| Aligned Y: {aligned_Y} |")
    print("|" + " " * 169 + "|")
    print("=" * 171)

if __name__ == "__main__":
    gap_cost, mismatch_cost, X, Y = read_text_file()
    print("=" * 171)
    print("|" + " " * 75 + "Sequence Alignment"+ " " * 75 + " |" )
    print("=" * 171)
    
    print(f"| Gap cost: {gap_cost} {" " * 155} |")
    print(f"| Mismatch cost: {mismatch_cost} {" " * 150} |")
    print(f"| X length: {len(X)}  {" " * 152} |")
    print(f"| Y length: {len(Y)}  {" " * 152} |")
    print("|" + " " * 169 + "|")
    
    main()
    
    print("|" + " " * 169 + "|")
    print(f"| X sequence (first 50 characters): {X[:50]} {" " * 82} |")
    print("|" + " " * 169 + "|")
    print(f"| Y sequence (first 50 characters): {Y[:50]} {" " * 82} |")
    print("|" + " " * 169 + "|")
    print("=" * 171)
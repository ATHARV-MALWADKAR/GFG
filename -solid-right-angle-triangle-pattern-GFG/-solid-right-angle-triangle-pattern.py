class Solution:
    def printPattern(self, n):
        # code here 
        
        for i in range(n):
            for j in range(i+1):
                print("*", end=" " )
            print()

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna
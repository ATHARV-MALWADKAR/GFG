class Solution:
    def rightPattern(self, n: int) -> None:
        # code here
        for i in range(n,0,-1):
            for j in range(1,i+1):
                print("*", end="")
            print()

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna
class Solution:
    def isValid(self, s: str) -> bool:
        # Write a function that iterates through each character of s.
        # For each character, if c is an open bracket, append to stack
        # If c is a closed bracket, check if it closes the bracket
        # on the top of the stack.
        # Assumes that s contains only brackets.

        # If uneven amount of characters, resolving all brackets impossible
        if len(s) % 2:
            return False

        # Need dictionary to map corresponding open/close brackets
        # to avoid 3 boolean statements
        pairs = {
            "(": ")",
            "{": "}",
            "[": "]"
        }
        # Stack to hold open brackets
        stack = []
        
        for c in s:
            # Open bracket case, append to top of stack
            if c in pairs:
                stack.append(c)
            # Closed bracket case
            else:
                # Stack is empty so no corresponding open bracket found, false
                if not stack:
                    return False

                top_element = stack.pop()

                # Close bracket does not match open bracket, false
                if pairs[top_element] != c:
                    return False

        # Open brackets still left on stack, no close brackets to close them, false
        if stack:
            return False

        return True
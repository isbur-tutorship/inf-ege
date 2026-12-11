import unittest


def solution(l):
    # Your code here
    l.sort()
    remainder = sum(l) % 3 
    
    if remainder != 0:
        A = {}
        s = 0
        B = []
        for i, item in enumerate(l):
            #print(item)
            #[print (elem, end=" ") for elem in l]
            #print()
            if item % 3 == 0:
                continue
            elif item % 3 == remainder:
                B = [i, item]
                break
            else:
                A[i]=item
            
                s = sum(A.values())

        
        if len(B) == 0 and s % 3 != remainder:
            return "0"
        elif len(B) != 0:
            l.pop(B[0])
        else:
            l = [e for i, e in enumerate(l) if i not in A.keys()]

    
    if len(l) == 0:
        return "0"
    elif sum(l) == 0:
        return "0"

    l.sort(reverse = True)
    return "".join([str(item) for item in l])

                        
class Tests(unittest.TestCase):

    def tests(self):
        self.assertEqual(solution([3, 1, 4, 1]), "4311")
        self.assertEqual(solution([3, 1, 4, 1, 5, 9]), "94311")
        self.assertEqual(solution([0]), "0")
        self.assertEqual(solution([0, 0, 0]), "0")
        self.assertEqual(solution([1, 1, 1]), "111")
        self.assertEqual(solution([1, 1]), "0")
        self.assertEqual(solution([3, 4, 4]), "3")


print(solution([3, 5, 5, 4, 4]))
unittest.main()
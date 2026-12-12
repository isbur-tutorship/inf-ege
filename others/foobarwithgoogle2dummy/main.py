import unittest


def solution(l):
    # Your code here
    l.sort()
    remainder = sum(l) % 3 
    
    
    if remainder != 0 and len(l) <= 2:
        return "0"
    elif remainder != 0 and len(l) > 2:
        for i, item in enumerate(l):
            l2 = [e for j, e in enumerate(l) if j != i]
            if sum(l2) % 3 == 0:
                l2.sort(reverse = True)
                return "".join([str(e) for e in l2])
            
        for i, item in enumerate(l):
            l2 = [e for j, e in enumerate(l) if j != i]
            for j, item in enumerate(l2):
                
                l3 = [e for k, e in enumerate(l2) if k != j]
               
                if sum(l3) % 3 == 0:
                    l3.sort(reverse = True)
                    return "".join([str(e) for e in l3])
            
        return "0"


    
    if sum(l) == 0:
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


print(solution([3, 4, 4]))
unittest.main()
class Fac:
    def show_fac(self, n):
        n=int(n)
        print(f"{n}! = ", end='')
        for i in range(n,0,-1):
            if i==1:
                print(f"{i}")
            else:
                print(f"{i}*", end='')
    def cal_fac(self, n):
        n=int(n)
        if n==0 or n==1:
            return 1
        else:
            return n * self.cal_fac(n-1)
    def loop_fac(self, n):
        n=int(n)
        result=1
        for i in range(n,0,-1):
            result *= i
        return result

    
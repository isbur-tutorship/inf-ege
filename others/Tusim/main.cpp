#include <iostream>
using namespace std;

long long int mod = 1791791791;
long long int cur, a, b;

void NextRand() {
    cur = (cur * a + b) % mod;
}

int main() {
    long long int n;
    cin >> n;
    cin >> cur >> a >> b;
    long long int f, s, fi, si;
    f = -1;
    for (long long int i = 1; i < n + 1; i++){
        NextRand();
        // cout << cur << " ";
        if (cur > f) {
            s = f;
            si = fi;
            f = cur;
            fi = i;
        } else if (cur == f && f != s) {
            s = cur;
            si = i;
        }
    }
    cout << fi << " " << si;
    return 0;
}
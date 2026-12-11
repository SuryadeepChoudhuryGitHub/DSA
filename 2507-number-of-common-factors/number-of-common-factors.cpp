class Solution {
public:
    int commonFactors(int a, int b) {
        int factor = 1;
        size_t count = 0;
        int maximum;
        if (a>b){maximum = a;}
        else{maximum = b;}

        while (true) {
            if (a%factor == 0 && b%factor == 0){
                count++;
                factor++;
            }
            else if (factor > maximum){
                break;
            }
            else{
                factor++;
            }
        }
        return count;
    }
};
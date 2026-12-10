class Solution {
public:
    int subtractProductAndSum(int n) {
        string temp = to_string(n);
        int sum = 0;
        int prod = 1;
        for (int i = 0; i < temp.size(); i++) {
            sum += (temp[i] - '0');
            prod *= (temp[i] - '0');
        }

        return prod-sum;
    }
};
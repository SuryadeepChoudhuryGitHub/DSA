class Solution {
public:
    int firstMatchingIndex(string s) {
        int length = s.size()-1;
        int i = 0, j = length-i;

        while (i <= j) {
            if (s[i] == s[j]) {
                return i;
            }
            j--;
            i++;
        }
        return -1;
    }
};
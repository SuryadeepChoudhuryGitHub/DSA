class Solution {
public:
    void moveZeroes(vector<int>& nums) {
        int m = 0;
        int i = 0;
        int n = nums.size();
        while (m < n) {
            if (nums[i] == 0) {
                nums.erase(nums.begin() + i);
                nums.push_back(0);
                m++;
            }
            else {
                m++;
                i++;
            }
        }
    }
};
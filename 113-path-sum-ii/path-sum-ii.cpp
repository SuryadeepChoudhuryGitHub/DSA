/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */
class Solution {
public:
    vector<vector<int>> output = {};
    vector<vector<int>> pathSum(TreeNode* root, int targetSum) {
        vector<int> temp  = {};
        tree(root, targetSum, temp, 0);
        return output;
    }

    void tree(TreeNode* node, int targetSum, vector<int> temp, int sum) {
        if (node == NULL) {
            return;
        }
        sum += node->val;
        temp.push_back(node->val);
        if (sum == targetSum && (node->left == NULL && node->right == NULL)) {
            output.push_back(temp);
        }
        tree(node->left, targetSum, temp, sum);
        tree(node->right, targetSum, temp, sum);

    }
};
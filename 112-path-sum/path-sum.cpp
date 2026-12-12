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
    bool output = false;
    bool hasPathSum(TreeNode* root, int targetSum) {
        tree(root, targetSum, 0);
        return output;
    }

    void tree(TreeNode* node, int targetSum, int sum) {
        if (node == NULL) {
            return;
        }
        sum += node->val;
        if (sum == targetSum && (node->left == NULL && node->right == NULL)) {
            output = true;
            return;
        }
        tree(node->left, targetSum, sum);
        tree(node->right, targetSum, sum);
    }

};
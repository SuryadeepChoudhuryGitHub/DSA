class Solution {
public:
    string interpret(string command) {
        string output = {};
        int skip = 1;
        for (int i = 0; i < command.size(); i+=skip) {
            skip = 1;
            if (command[i] == '(') {
                if (command[i+1] == ')') {
                    output += "o";
                    skip = 2;
                }
            }
            else if (command[i] != ')') {
                output += command[i];
            }
        }
        return output;
    }
};
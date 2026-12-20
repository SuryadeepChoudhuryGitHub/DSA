class Solution {
public:
    bool strongPasswordCheckerII(string password) {
        bool lowercase = false, uppercase = false, digit = false, special_char = false;
        string special = "!@#$%^&*()-+";
        if (password.size() < 8) {
            return false;
        }

        for(int i = 0, n = password.size(); i<n; i++) {
            if (i != password.size()-1) {
                if (password[i] == password[i+1]) {
                    return false;
                }
            }
            if (password[i] >= 65 && password[i] <=90 && uppercase == false) {
                uppercase = true;
            }
            if (password[i] >= 97 && password[i] <= 122 && lowercase == false) {
                lowercase = true;
            }
            if (password[i] >= 48 && password[i] <=57 && digit == false) {
                digit = true;
            }
            for (int j = 0; j < special.size(); j++) {
                if (password[i] == special[j]) {
                    special_char = true;
                }
            }
        } 
        if (lowercase + uppercase + digit + special_char == 4) {
            return true;
        }       
        else {
            return false;
        }
    }
};
class Solution {
public:
    bool checkPerfectNumber(int num) {
        if(num <= 1){
            return false;
        }

        int sum = 1;

        for(int j = 2; j <= num/i; i++){
            if(num % j == 0){
                sum += j;

                if(j != num/j){
                    sum += num/j;
                }
            }
        }

        return sum == num;
    }
};

int main (){

    return 0;
}
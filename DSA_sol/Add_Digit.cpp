class Solution {
public:
    int addDigits(int num){
        while(num >= 10){
            int summ = 0;
            while(num > 0){
                summ = summ + (num % 10);
                num = num / 10;
            }
            num = summ;
        }
        return num;
    }
};
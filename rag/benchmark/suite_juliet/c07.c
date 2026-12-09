#include "std_testcase.h"
void step1()
{
    int data;
    data = 0;
    data = RAND32();
    if(data < 0)
    {
        int result = data * 2;
        printIntLine(result);
    }
}
static void step3()
{
    int data;
    data = 0;
    data = -2;
    if(data < 0)
    {
        int result = data * 2;
        printIntLine(result);
    }
}
static void step4()
{
    int data;
    data = 0;
    data = RAND32();
    if(data < 0)
    {
        if (data > (INT_MIN/2))
        {
            int result = data * 2;
            printIntLine(result);
        }
        else
        {
            printLine("data value is too small to perform multiplication.");
        }
    }
}
void step2()
{
    step3();
    step4();
}

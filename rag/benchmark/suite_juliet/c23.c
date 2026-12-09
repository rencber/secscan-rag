#include "std_testcase.h"
void step1()
{
    int data;
    data = -1;
    data = INT_MAX / 2 + 2;
    {
        size_t i;
        int *intPointer;
        intPointer = (int*)malloc(data * sizeof(int));
        if (intPointer == NULL) {exit(-1);}
        for (i = 0; i < (size_t)data; i++)
        {
            intPointer[i] = 0;
        }
        printIntLine(intPointer[0]);
        free(intPointer);
    }
}
static void step3()
{
    int data;
    data = -1;
    data = 20;
    {
        size_t i;
        int *intPointer;
        intPointer = (int*)malloc(data * sizeof(int));
        if (intPointer == NULL) {exit(-1);}
        for (i = 0; i < (size_t)data; i++)
        {
            intPointer[i] = 0;
        }
        printIntLine(intPointer[0]);
        free(intPointer);
    }
}
void step2()
{
    step3();
}

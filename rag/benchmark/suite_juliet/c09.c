#include "std_testcase.h"
#include <wchar.h>
void step1()
{
    char * data;
    char dataBuffer[100];
    data = dataBuffer;
    memset(data, 'A', 100-1);
    data[100-1] = '\0';
    {
        char dest[50] = "";
        strcat(dest, data);
        printLine(data);
    }
}
static void step3()
{
    char * data;
    char dataBuffer[100];
    data = dataBuffer;
    memset(data, 'A', 50-1);
    data[50-1] = '\0';
    {
        char dest[50] = "";
        strcat(dest, data);
        printLine(data);
    }
}
void step2()
{
    step3();
}

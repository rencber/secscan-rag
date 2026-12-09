#include "std_testcase.h"
#include <wchar.h>
void step1()
{
    char * data;
    char dataABuffer[50];
    char dataBBuffer[100];
    memset(dataABuffer, 'A', 50-1);
    dataABuffer[50-1] = '\0';
    memset(dataBBuffer, 'A', 100-1);
    dataBBuffer[100-1] = '\0';
    data = dataABuffer;
    {
        size_t i, destLen;
        char dest[100];
        memset(dest, 'C', 100-1);
        dest[100-1] = '\0';
        destLen = strlen(dest);
        for (i = 0; i < destLen; i++)
        {
            dest[i] = data[i];
        }
        dest[100-1] = '\0';
        printLine(dest);
    }
}
static void step3()
{
    char * data;
    char dataABuffer[50];
    char dataBBuffer[100];
    memset(dataABuffer, 'A', 50-1);
    dataABuffer[50-1] = '\0';
    memset(dataBBuffer, 'A', 100-1);
    dataBBuffer[100-1] = '\0';
    data = dataBBuffer;
    {
        size_t i, destLen;
        char dest[100];
        memset(dest, 'C', 100-1);
        dest[100-1] = '\0';
        destLen = strlen(dest);
        for (i = 0; i < destLen; i++)
        {
            dest[i] = data[i];
        }
        dest[100-1] = '\0';
        printLine(dest);
    }
}
void step2()
{
    step3();
}

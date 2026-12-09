#include "std_testcase.h"
#include <wchar.h>
void step1()
{
    char * data;
    char * dataABuffer = (char *)ALLOCA(50*sizeof(char));
    char * dataBBuffer = (char *)ALLOCA(100*sizeof(char));
    memset(dataABuffer, 'A', 50-1);
    dataABuffer[50-1] = '\0';
    memset(dataBBuffer, 'A', 100-1);
    dataBBuffer[100-1] = '\0';
    data = dataABuffer;
    {
        char dest[100];
        memset(dest, 'C', 100-1);
        dest[100-1] = '\0';
        memmove(dest, data, strlen(dest)*sizeof(char));
        dest[100-1] = '\0';
        printLine(dest);
    }
}
static void step3()
{
    char * data;
    char * dataABuffer = (char *)ALLOCA(50*sizeof(char));
    char * dataBBuffer = (char *)ALLOCA(100*sizeof(char));
    memset(dataABuffer, 'A', 50-1);
    dataABuffer[50-1] = '\0';
    memset(dataBBuffer, 'A', 100-1);
    dataBBuffer[100-1] = '\0';
    data = dataBBuffer;
    {
        char dest[100];
        memset(dest, 'C', 100-1);
        dest[100-1] = '\0';
        memmove(dest, data, strlen(dest)*sizeof(char));
        dest[100-1] = '\0';
        printLine(dest);
    }
}
void step2()
{
    step3();
}

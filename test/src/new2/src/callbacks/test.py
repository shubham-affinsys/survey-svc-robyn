from rest_framework import status
import jpype.imports
from rest_framework.response import Response
#
#
#
def callback(request,*args,**kwargs):
    #
    print(jpype.isJVMStarted())
    from jpype import java

    # Get JVM system properties
    props = java.lang.System.getProperties()
    print(props)
    from jpype import imports
    print("Imports ",imports._JDOMAINS)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    print(DigitalSignatureClient3)
    
    return Response({}, status=status.HTTP_200_OK)
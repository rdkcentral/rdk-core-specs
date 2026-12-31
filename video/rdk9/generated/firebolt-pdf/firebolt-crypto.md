# Extracted firebolt-crypto

Source: `Firebolt 9 Crypto API Specifications.pdf`
SHA-256: `e3b70b382edfc2b0d50e21e4ca0c74db131b690833e478d80eac537fc1d6e903`

> This file is generated from the PDF for review. It is not a replacement for the curated JSON.

## Page 1

```text
Firebolt 9 Crypto   API  Specification                                       
                                                                                    
        Document status APPROVED                                                    
                                                                                    
        Author    Thamarai Selvi N Muthusamy                                        
                                                                                    
                                                                                    
        API version Link Summary                                                    
                                                                                    
       0.1             First full approved version. Approved in Firebolt Crypto WG on 08 Okt 26
                                                                                    
       Interpretation                                                               
                                                                                    
       This page is an abstract, language-independent definition of the Firebolt Crypto API. The following terms are used:
                                                                                    
           Term    Meaning                                                          
       1  enum     an instance of a type that can have one of a pre-defined set of values. Typically represented by a string in JSON-RPC, but an
                   integer in C++                                                   
       2  list of  an ordered collection of values                                  
                                                                                    
       3  list of... an unordered collection of values                              
          unordered                                                                 
       4  one of   an instance of a primitive type, such as unsigned or string, that can have one of a pre-defined set of values. Not an enum
       5  monotonic a numeric value that is greater than the last instance of that attribute
       6  generic error an error that can be returned by any method call, documented in the Errors section
       7  specific error an error that can be returned by specific methods, documented along with the method
                                                                                    
                                                                                    
       Key                                                                          
                                                                                    
        Color Meaning                                                               
                                                                                    
       Green Approved - ready for development                                       
       Red  Not approved - not ready for development                                
                                                                                    
       Types                                                                        
                                                                                    
                                                                                    
           Type Definition                                                          
       1  unsigned 32-bit unsigned integer                                          
       2  double 64-bit double-precision floating point number                      
                                                                                    
       3  byte  8 bit integer                                                       
                                                                                    
       Errors                                                                       
                                                                                    
           Class ID Error              Notes                                        
                                                                                    
       1  Generic - Authentication Failed Operation not permitted for specific app credentials - example, when an app tries to use
               xxxxh                  another apps credentials                      
       2       -  Invalid Parameters  Null or Invalid parameters                    
               xxxxg                                                                
       3       -  Operation failed    Includes any resourcing errors, operation not allowed / supported, any internal or hardware
               xxxxa                  error
```

### Table 1

```text
Document status | APPROVED
Author | Thamarai Selvi N Muthusamy
```

### Table 2

```text
API version | Link | Summary
0.1 |  | First full approved version. Approved in Firebolt Crypto WG on 08 Okt 26
```

### Table 3

```text
 | Term | Meaning
1 | enum | an instance of a type that can have one of a pre-defined set of values. Typically represented by a string in JSON-RPC, but an
integer in C++
2 | list of | an ordered collection of values
3 | list of...
unordered | an unordered collection of values
4 | one of | an instance of a primitive type, such as unsigned or string, that can have one of a pre-defined set of values. Not an enum
5 | monotonic | a numeric value that is greater than the last instance of that attribute
6 | generic error | an error that can be returned by any method call, documented in the Errors section
7 | specific error | an error that can be returned by specific methods, documented along with the method
```

### Table 4

```text
Color | Meaning
Green | Approved - ready for development
Red | Not approved - not ready for development
```

### Table 5

```text
 | Type | Definition
1 | unsigned | 32-bit unsigned integer
2 | double | 64-bit double-precision floating point number
3 | byte | 8 bit integer
```

### Table 6

```text
 | Class | ID | Error |  | Notes
1 | Generic | -
xxxxh | Authentication Failed |  | Operation not permitted for specific app credentials - example, when an app tries to use
another apps credentials
2 |  | -
xxxxg | Invalid Parameters |  | Null or Invalid parameters
3 |  | -
xxxxa | Operation failed |  | Includes any resourcing errors, operation not allowed / supported, any internal or hardware
error
```

## Page 2

```text
4  Specific - File to be loaded is not available or                          
               xxxxb corrupted                                                      
       5       -  File name does not represent valid                                
               xxxxc key name                                                       
       6       -  Invalid key type xxx                                              
               xxxxd                                                                
       7       -  Invalid key                                                       
               xxxxe                                                                
       8       -  Session to be reinitialized The vault session is invalidated. It needs to be reinitialized before next usage.
               xxxxf                                                                
       9       -xxxxi Invalid Init Data Length of IV or nonce supplied as parameter is not equal to the expected length
       10      -xxxxj Data size exceeded                                            
       11      -  Key Provision Error                                               
               xxxxk                                                                
       12      -xxxxl Too small output buffer                                       
       13      -  Sealed Key Cannot Export Error                                    
               xxxxm                                                                
                                                                                    
       Methods                                                                      
                                                                                    
           Module Method Parameters Returns Specific C++17 JS Description           
                                       errors                                       
       1  Crypto generateKey                 Yes  No Generate symmetric algorithm key file, load it into key store and
                      keyParam - enum keyId - -xxxxa - provide handle for further access. Generated key this way shall
                         AES128  unsigned Key        be considered local to the application generating it - shall not be
                         AES256          Creation    shared. Not persisted during this call. To use exportKey in case
                         HMAC128         Error       persistence is required.       
                         HMAC160         -xxxxe -                                   
                         HMAC256         Invalid     If keyUsage is omitted, the platform will assume all keyUsages
                      keyUsage - list of File name   corresponding to the keyParam. 
                      enums, unordered - -xxxxd -                                   
                      optional           Invalid                                    
                         ENCRYPT         key type                                   
                         DECRYPT                                                    
                         SIGN                                                       
                         VERIFY                                                     
                         DERIVE                                                     
                         WRAP                                                       
                         UNWRAP                                                     
       2  Crypto generateKe           None   Yes  No Generates an ephemeral or application-scoped Diffie-Hellman
               yPair  algorithm - enum privateKeyId  public/private key pair. Can be used for subsequent AUTH_DH
                         AUTH_DH - unsigned          derivation.                    
                                 publicKeyId                                        
                    Optional parameter for - unsigned                               
                    DH algorithm(s):                                                
                                                     Mapping from Netflix APIs:     
                    {                                                               
                                                     generatorG; // from base_buf   
                      primeP - list of                                              
                      bytes, ordered                 primeP; // from modulus        
                      (most-significant                                             
                      one first)                                                    
                      generatorG -                                                  
                      unsigned                                                      
                    }                                                               
                    Optional parameter for                                          
                    RSA algo (not supported,                                        
                    just for ex):                                                   
                    {                                                               
                      modulusBits -                                                 
                      unsigned                                                      
                      publicExponent                                                
                      - unsigned                                                    
                    }
```

### Table 1

```text
4 | Specific | -
xxxxb | File to be loaded is not available or
corrupted |  | 
5 |  | -
xxxxc | File name does not represent valid
key name |  | 
6 |  | -
xxxxd | Invalid key type | xxx | 
7 |  | -
xxxxe | Invalid key |  | 
8 |  | -
xxxxf | Session to be reinitialized |  | The vault session is invalidated. It needs to be reinitialized before next usage.
9 |  | -xxxxi | Invalid Init Data |  | Length of IV or nonce supplied as parameter is not equal to the expected length
10 |  | -xxxxj | Data size exceeded |  | 
11 |  | -
xxxxk | Key Provision Error |  | 
12 |  | -xxxxl | Too small output buffer |  | 
13 |  | -
xxxxm | Sealed Key Cannot Export Error |  | 
```

### Table 2

```text
 | Module | Method | Parameters | Returns | Specific
errors | C++17 | JS | Description
1 | Crypto | generateKey | keyParam - enum
AES128
AES256
HMAC128
HMAC160
HMAC256
keyUsage - list of
enums, unordered -
optional
ENCRYPT
DECRYPT
SIGN
VERIFY
DERIVE
WRAP
UNWRAP | keyId -
unsigned | -xxxxa -
Key
Creation
Error
-xxxxe -
Invalid
File name
-xxxxd -
Invalid
key type | Yes | No | Generate symmetric algorithm key file, load it into key store and
provide handle for further access. Generated key this way shall
be considered local to the application generating it - shall not be
shared. Not persisted during this call. To use exportKey in case
persistence is required.
If keyUsage is omitted, the platform will assume all keyUsages
corresponding to the keyParam.
2 | Crypto | generateKe
yPair | algorithm - enum
AUTH_DH
Optional parameter for
DH algorithm(s):
{
primeP - list of
bytes, ordered
(most-significant
one first)
generatorG -
unsigned
}
Optional parameter for
RSA algo (not supported,
just for ex):
{
modulusBits -
unsigned
publicExponent
- unsigned
} | privateKeyId
- unsigned
publicKeyId
- unsigned | None | Yes | No | Generates an ephemeral or application-scoped Diffie-Hellman
public/private key pair. Can be used for subsequent AUTH_DH
derivation.
Mapping from Netflix APIs:
generatorG; // from base_buf
primeP; // from modulus
```

## Page 3

```text
3  Crypto loadKey                     Yes  No Load a pre-provisioned key by locator
                      keyName - string, unsigned -xxxxb -                           
                      locator that points - keyId Not                               
                      to a key that is pre- (Reference available                    
                      provisioned to the or                                         
                      provisionType - loaded key) corrupted                         
                      enum - optional    -xxxxc -                                   
                         pre-            Does not                                   
                         provisioned     represent                                  
                         (global)        valid key                                  
       4  Crypto unloadKey     None   None   Yes  No Delete key from key store (may mean unload key from TA if
                      keyId - unsigned               used).                         
       5  Crypto keyExists                   Yes  No Returns true if a valid key exists (loaded to be used) with the key
                      keyName - string bool -xxxxh - name. Returns false otherwise. 
                                 unsigned - Authentic                               
                                 keyId   ation                                      
                                         failure                                    
       6  Crypto getKeyInfo                  Yes  No Get key info / size from keystore
                      keyId - unsigned keyType - -xxxxe -                           
                                 enum    Invalid                                    
                                   PUBL  key                                        
                                   IC                                               
                                   PRIV                                             
                                   ATE                                              
                                   SYM                                              
                                   METR                                             
                                   IC                                               
                                 keyUsage -                                         
                                 list of                                            
                                 enums,                                             
                                 unordered                                          
                                   ENCR                                             
                                   YPT                                              
                                   DECR                                             
                                   YPT                                              
                                   SIGN                                             
                                   VERI                                             
                                   FY                                               
                                   DERI                                             
                                   VE                                               
                                   WRAP                                             
                                   UNW                                              
                                   RAP                                              
                                 keyAlgo -                                          
                                 enum                                               
                                   AES_                                             
                                   CBC                                              
                                   AES_                                             
                                   CTR                                              
                                   SHA2                                             
                                   56                                               
                                   SHA3                                             
                                   84                                               
                                   SHA5                                             
                                   12                                               
                                   AUTH                                             
                                   _DH                                              
                                   DH                                               
       7  Crypto flushKeys None None  None   Yes  No Unloads all the keys loaded until now. They cannot be used
                                                     again. Returns INVALID_KEY error on further key usage.
       8  Crypto importKey                   Yes  No Load the exported key material from the same device / platform
                      keyType - enum keyId - -xxxxk - into the key store.           
                         PUBLIC  unsigned Key                                       
                         PRIVATE (Reference Provision  Verifies integrity and device binding before creating a key
                         SYMMETRIC to the Error        Rejects corrupted or foreign-device blobs
                      Import/Export Type loaded key)   Does not create a partially usable key on failure
                      - enum                           May return a different key ID from the original
                         Protected                                                  
                         Clear                                                      
                      Key blob to be                                                
                      imported - device-                                            
                      bound, integrity-                                             
                      protected,                                                    
                      confidentiality-                                              
                      protected blob                                                
       9  Crypto exportKey                   Yes  No Exports the key material for usage by the platform after an import.
                      keyId - unsigned keyBlob - -xxxxm -                           
                      Import/Export Type list of bytes, Sealed Protected export shall preserve key material and all platform key
                      - enum     ordered Key         metadata required to restore equivalent key behavior. The
                         Protected (most- Cannot     returned blob shall be device-bound, integrity-protected, and
                         Clear   significant Export  confidentiality-protected.     
                                 one first) Error                                   
                                         -xxxxe -                                   
                                         Invalid                                    
                                         key
```

### Table 1

```text
3 | Crypto | loadKey | keyName - string,
locator that points
to a key that is pre-
provisioned
provisionType -
enum - optional
pre-
provisioned
(global) | unsigned
- keyId
(Reference
to the
loaded key) | -xxxxb -
Not
available
or
corrupted
-xxxxc -
Does not
represent
valid key | Yes | No | Load a pre-provisioned key by locator
4 | Crypto | unloadKey | keyId - unsigned | None | None | Yes | No | Delete key from key store (may mean unload key from TA if
used).
5 | Crypto | keyExists | keyName - string | bool
unsigned -
keyId | -xxxxh -
Authentic
ation
failure | Yes | No | Returns true if a valid key exists (loaded to be used) with the key
name. Returns false otherwise.
6 | Crypto | getKeyInfo | keyId - unsigned | keyType -
enum
PUBL
IC
PRIV
ATE
SYM
METR
IC
keyUsage -
list of
enums,
unordered
ENCR
YPT
DECR
YPT
SIGN
VERI
FY
DERI
VE
WRAP
UNW
RAP
keyAlgo -
enum
AES_
CBC
AES_
CTR
SHA2
56
SHA3
84
SHA5
12
AUTH
_DH
DH | -xxxxe -
Invalid
key | Yes | No | Get key info / size from keystore
7 | Crypto | flushKeys | None | None | None | Yes | No | Unloads all the keys loaded until now. They cannot be used
again. Returns INVALID_KEY error on further key usage.
8 | Crypto | importKey | keyType - enum
PUBLIC
PRIVATE
SYMMETRIC
Import/Export Type
- enum
Protected
Clear
Key blob to be
imported - device-
bound, integrity-
protected,
confidentiality-
protected blob | keyId -
unsigned
(Reference
to the
loaded key) | -xxxxk -
Key
Provision
Error | Yes | No | Load the exported key material from the same device / platform
into the key store.
Verifies integrity and device binding before creating a key
Rejects corrupted or foreign-device blobs
Does not create a partially usable key on failure
May return a different key ID from the original
9 | Crypto | exportKey | keyId - unsigned
Import/Export Type
- enum
Protected
Clear | keyBlob -
list of bytes,
ordered
(most-
significant
one first) | -xxxxm -
Sealed
Key
Cannot
Export
Error
-xxxxe -
Invalid
key | Yes | No | Exports the key material for usage by the platform after an import.
Protected export shall preserve key material and all platform key
metadata required to restore equivalent key behavior. The
returned blob shall be device-bound, integrity-protected, and
confidentiality-protected.
```

## Page 4

```text
10 Crypto sign                        Yes  No Calculate the MAC / signature value and returns.
                      algorithm - enum outputData -xxxxc /                          
                         HMAC    Offset - Invalid    keyId shall match with a loaded key compatible with the selected
                      keyId - unsigned unsigned key  algorithm.                     
                      (Reference to the outputDataL -xxxxd /                        
                      loaded key) ength - Invalid    Examples:                      
                      digestAlgorithm - unsigned key type                           
                      enum               -xxxxf /    - HMAC: secret symmetric key   
                         SHA-256         Session                                    
                      inputDataOffset -  to be                                      
                      unsigned           reinitializ                                
                      inputDataLength -  ed                                         
                      unsigned           -xxxxl -                                   
                                         Output                                     
                                         buffer                                     
                                         too small                                  
       11 Crypto verify                      Yes  No Calculate the MAC / signature value and verifies if the expected
                      algorithm - enum bool - -xxxxx / signature matches. Returns true if verification is successful or
                         HMAC    verification Invalid returns false.                
                      keyId - unsigned (R status key                                
                      eference to the    -xxxxd /    keyId shall match with a loaded key compatible with the selected
                      loaded key)        Invalid     algorithm.                     
                      digestAlgorithm -  key type                                   
                      enum               -xxxxy /    Examples:                      
                         SHA256          Session                                    
                      inputDataOffset -  to be       - HMAC: secret symmetric key   
                      unsigned           reinitializ                                
                      inputDataLength -  ed                                         
                      unsigned                                                      
                      expectedSignature                                             
                      Offset - unsigned                                             
                      expectedSignatureL                                            
                      ength - unsigned                                              
       12 Crypto encrypt                     Yes  No Returns the data after encryption. Input data to encrypt shall not
                      cipherAlgorithm - encryptData -xxxxi - exceed 1 MB of size.   
                      enum       Offset - Invalid                                   
                         AES_CBC unsigned Init Data  Length of encrypted data is returned as 0 on any errors.
                      keyId - unsigned encryptData length                           
                      (Reference to the Length - -xxxxj - For AES_CBC algorithm:    
                      loaded key) unsigned Input                                    
                      initDataOffset -   data size     Expects IV as initData of 16 bytes in length
                      unsigned (optional) exceeded     Null/missing IV: invalid     
                      InitDataLength -   the           All-zero 16-byte IV: syntactically valid, though generally
                      unsigned (optional) supporte     discouraged                  
                      inputDataOffset -  d limits      inputData contains the buffer to be encrypted
                      unsigned           -xxxxl -      Performs no padding. Input length must be a multiple of 16
                      inputDataLength -  Output                                     
                      unsigned           buffer      For other algorithms, in future:
                                         too small                                  
                                         -xxxxe -    Nonce can be passed as initData as well.
                                         Invalid                                    
                                         key                                        
       13 Crypto decrypt                     Yes  No Returns the decrypted clear data. Input data to decrypt shall not
                      algorithm - enum outputData -xxxxj - exceed 1.5 MB of data.   
                         AES_CBC Offset - Input                                     
                      keyId - unsigned unsigned data size length of output data is returned as 0 on any errors
                      (Reference to the outputDataL exceeded                        
                      loaded key) ength - the        For AES_CBC algorithm:         
                      initDataOffset - unsigned supporte                            
                      unsigned           d limits      Expects IV as initData of 16 bytes in length
                      initDataLength -   -xxxxl -      Null/missing IV: invalid     
                      unsigned           Output        All-zero 16-byte IV: syntactically valid, though generally
                      encryptDataOffset - buffer       discouraged                  
                      unsigned           too small     inputData contains the buffer to be decrypted.
                      encryptDataLength  -xxxxe -                                   
                      - unsigned         Invalid                                    
                                         key                                        
       14 Crypto deriveSessi          None   Yes  No Performs authenticated DH key derivation (Authenticated Diffie-
               onKeys algorithm - enum encryptionK   Hellman)                       
                         AUTH_DH eyId -                                             
                      privateKeyId - unsigned                                       
                      unsigned   hmacKeyId                                          
                      peerPublicKeyId - - unsigned                                  
                      unsigned   wrappingKe                                         
                      derivationKeyId - yId -                                       
                      unsigned   unsigned                                           
       15 Crypto generateRa                  Yes  No Returns cryptographically random data of specified length.
               ndom   numOfBytes - randomValu -xxxxh - Random value encoded is of length passed in as parameter
                      Number of bytes e - list of Authentic                         
                                 bytes,  ation                                      
                                 ordered failure                                    
                                 (most-  -xxxxa -                                   
                                 significant Operation                              
                                 one first) failed
```

### Table 1

```text
10 | Crypto | sign | algorithm - enum
HMAC
keyId - unsigned
(Reference to the
loaded key)
digestAlgorithm -
enum
SHA-256
inputDataOffset -
unsigned
inputDataLength -
unsigned | outputData
Offset -
unsigned
outputDataL
ength -
unsigned | -xxxxc /
Invalid
key
-xxxxd /
Invalid
key type
-xxxxf /
Session
to be
reinitializ
ed
-xxxxl -
Output
buffer
too small | Yes | No | Calculate the MAC / signature value and returns.
keyId shall match with a loaded key compatible with the selected
algorithm.
Examples:
- HMAC: secret symmetric key
11 | Crypto | verify | algorithm - enum
HMAC
keyId - unsigned (R
eference to the
loaded key)
digestAlgorithm -
enum
SHA256
inputDataOffset -
unsigned
inputDataLength -
unsigned
expectedSignature
Offset - unsigned
expectedSignatureL
ength - unsigned | bool -
verification
status | -xxxxx /
Invalid
key
-xxxxd /
Invalid
key type
-xxxxy /
Session
to be
reinitializ
ed | Yes | No | Calculate the MAC / signature value and verifies if the expected
signature matches. Returns true if verification is successful or
returns false.
keyId shall match with a loaded key compatible with the selected
algorithm.
Examples:
- HMAC: secret symmetric key
12 | Crypto | encrypt | cipherAlgorithm -
enum
AES_CBC
keyId - unsigned
(Reference to the
loaded key)
initDataOffset -
unsigned (optional)
InitDataLength -
unsigned (optional)
inputDataOffset -
unsigned
inputDataLength -
unsigned | encryptData
Offset -
unsigned
encryptData
Length -
unsigned | -xxxxi -
Invalid
Init Data
length
-xxxxj -
Input
data size
exceeded
the
supporte
d limits
-xxxxl -
Output
buffer
too small
-xxxxe -
Invalid
key | Yes | No | Returns the data after encryption. Input data to encrypt shall not
exceed 1 MB of size.
Length of encrypted data is returned as 0 on any errors.
For AES_CBC algorithm:
Expects IV as initData of 16 bytes in length
Null/missing IV: invalid
All-zero 16-byte IV: syntactically valid, though generally
discouraged
inputData contains the buffer to be encrypted
Performs no padding. Input length must be a multiple of 16
For other algorithms, in future:
Nonce can be passed as initData as well.
13 | Crypto | decrypt | algorithm - enum
AES_CBC
keyId - unsigned
(Reference to the
loaded key)
initDataOffset -
unsigned
initDataLength -
unsigned
encryptDataOffset -
unsigned
encryptDataLength
- unsigned | outputData
Offset -
unsigned
outputDataL
ength -
unsigned | -xxxxj -
Input
data size
exceeded
the
supporte
d limits
-xxxxl -
Output
buffer
too small
-xxxxe -
Invalid
key | Yes | No | Returns the decrypted clear data. Input data to decrypt shall not
exceed 1.5 MB of data.
length of output data is returned as 0 on any errors
For AES_CBC algorithm:
Expects IV as initData of 16 bytes in length
Null/missing IV: invalid
All-zero 16-byte IV: syntactically valid, though generally
discouraged
inputData contains the buffer to be decrypted.
14 | Crypto | deriveSessi
onKeys | algorithm - enum
AUTH_DH
privateKeyId -
unsigned
peerPublicKeyId -
unsigned
derivationKeyId -
unsigned | encryptionK
eyId -
unsigned
hmacKeyId
- unsigned
wrappingKe
yId -
unsigned | None | Yes | No | Performs authenticated DH key derivation (Authenticated Diffie-
Hellman)
15 | Crypto | generateRa
ndom | numOfBytes -
Number of bytes | randomValu
e - list of
bytes,
ordered
(most-
significant
one first) | -xxxxh -
Authentic
ation
failure
-xxxxa -
Operation
failed | Yes | No | Returns cryptographically random data of specified length.
Random value encoded is of length passed in as parameter
```

## Page 5

```text

```

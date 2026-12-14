
global tx_is_ascii_letter

section .text

; int tx_is_ascii_letter(int character)
; Input: EDI
; Output: EAX

tx_is_ascii_letter:

    cmp edi, 'A'
    jb .check_lower

    cmp edi, 'Z'
    jbe .yes

.check_lower:

    cmp edi, 'a'
    jb .no

    cmp edi, 'z'
    ja .no

.yes:
    mov eax, 1
    ret

.no:
    xor eax, eax
    ret

section .note.GNU-stack noalloc noexec nowrite progbits

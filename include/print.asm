
print_str:
    mov ax, 0xB800     
    mov es, ax
    mov ax, 80*2       
    mul dh           
    add ax, dx     
    shl ax, 1         
    mov di, ax     
    mov ah, 0x0F    
.char_loop:
    lodsb          
    test al, al
    jz .done       
    stosw           
    jmp .char_loop
.done:
    ret


itoa:
    mov cx, 10         
    mov bx, 0        
.div_loop:
    xor dx, dx      
    div cx
	add dl, '0' 	
    push dx          
    inc bx          
    test ax, ax     
    jnz .div_loop   
.pop_loop:
    pop ax            
    mov [di], al     
    inc di
    dec bx
    jnz .pop_loop
    mov byte [di], 0 
    ret
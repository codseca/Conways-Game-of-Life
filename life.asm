; Corrected Conway's Game of Life Neighbor Counter (emu8086)

org 100h

grid         db 4096 dup(0)
row_byte     db 0
col_byte     db 0
neighbor_r   db 0
neighbor_c   db 0
count        db 0

LIVE_CELL    equ 1


compute_neighbors:
    mov count, 0

    mov al, row_byte
    mov neighbor_r, al

outer_loop_r:
    mov al, col_byte
    mov neighbor_c, al

outer_loop_c:

    mov dl, neighbor_r
    sub dl, row_byte
    cmp dl, 0
    je skip_center

    mov dl, neighbor_c
    sub dl, col_byte
    cmp dl, 0
    je skip_center

    mov bl, neighbor_r
    cmp bl, 0
    jl skip_neighbor
    cmp bl, 63
    jg skip_neighbor

    mov bl, neighbor_c
    cmp bl, 0
    jl skip_neighbor
    cmp bl, 63
    jg skip_neighbor

    mov al, neighbor_r
    mov ah, 0
    mov cl, 64
    mul cl
    mov di, ax

    mov al, neighbor_c
    mov ah, 0
    add di, ax

    cmp BYTE PTR [grid + di], LIVE_CELL
    jne skip_neighbor
    inc count

skip_neighbor:
skip_center:

    inc neighbor_c
    mov al, neighbor_c
    cmp al, col_byte+2
    jle outer_loop_c

    inc neighbor_r
    mov al, neighbor_r
    cmp al, row_byte+2
    jle outer_loop_r

ret

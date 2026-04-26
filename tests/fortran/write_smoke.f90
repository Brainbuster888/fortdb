program write_smoke
  use fortdb
  implicit none

  type(database) :: db
  integer(kind=4) :: i4(3)
  real(kind=8) :: r8(2,2)
  character(len=5) :: names(2)

  call init_fortdb
  i4=(/1,2,3/)
  r8=reshape((/1.0d0,2.0d0,3.0d0,4.0d0/),(/2,2/))
  names=(/'alpha','beta '/)

  call db%initialize('fortran_smoke.bin')
  call db%add('i4',i4)
  call db%add('r8',r8)
  call db%add('names',names)
end program write_smoke

.text
.p2align 2
.globl L_hb_p64
L_hb_p64:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_64
L_hbsB_64:
  st64b x4, [x29]
L_hbnB_64:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_64
L_hbsA_64:
  st64b x0, [x29]
L_hbnA_64:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_65
L_hbsB_65:
  st64b x4, [x29]
L_hbnB_65:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_65
L_hbsA_65:
  st64b x0, [x29]
L_hbnA_65:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_66
L_hbsB_66:
  st64b x4, [x29]
L_hbnB_66:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_66
L_hbsA_66:
  st64b x0, [x29]
L_hbnA_66:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_67
L_hbsB_67:
  st64b x4, [x29]
L_hbnB_67:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_67
L_hbsA_67:
  st64b x0, [x29]
L_hbnA_67:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_68
L_hbsB_68:
  st64b x4, [x29]
L_hbnB_68:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_68
L_hbsA_68:
  st64b x0, [x29]
L_hbnA_68:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_69
L_hbsB_69:
  st64b x4, [x29]
L_hbnB_69:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_69
L_hbsA_69:
  st64b x0, [x29]
L_hbnA_69:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_70
L_hbsB_70:
  st64b x4, [x29]
L_hbnB_70:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_70
L_hbsA_70:
  st64b x0, [x29]
L_hbnA_70:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_71
L_hbsB_71:
  st64b x4, [x29]
L_hbnB_71:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_71
L_hbsA_71:
  st64b x0, [x29]
L_hbnA_71:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_72
L_hbsB_72:
  st64b x4, [x29]
L_hbnB_72:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_72
L_hbsA_72:
  st64b x0, [x29]
L_hbnA_72:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_73
L_hbsB_73:
  st64b x4, [x29]
L_hbnB_73:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_73
L_hbsA_73:
  st64b x0, [x29]
L_hbnA_73:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_74
L_hbsB_74:
  st64b x4, [x29]
L_hbnB_74:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_74
L_hbsA_74:
  st64b x0, [x29]
L_hbnA_74:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_75
L_hbsB_75:
  st64b x4, [x29]
L_hbnB_75:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_75
L_hbsA_75:
  st64b x0, [x29]
L_hbnA_75:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_76
L_hbsB_76:
  st64b x4, [x29]
L_hbnB_76:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_76
L_hbsA_76:
  st64b x0, [x29]
L_hbnA_76:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_77
L_hbsB_77:
  st64b x4, [x29]
L_hbnB_77:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_77
L_hbsA_77:
  st64b x0, [x29]
L_hbnA_77:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_78
L_hbsB_78:
  st64b x4, [x29]
L_hbnB_78:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_78
L_hbsA_78:
  st64b x0, [x29]
L_hbnA_78:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_79
L_hbsB_79:
  st64b x4, [x29]
L_hbnB_79:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_79
L_hbsA_79:
  st64b x0, [x29]
L_hbnA_79:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_80
L_hbsB_80:
  st64b x4, [x29]
L_hbnB_80:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_80
L_hbsA_80:
  st64b x0, [x29]
L_hbnA_80:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_81
L_hbsB_81:
  st64b x4, [x29]
L_hbnB_81:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_81
L_hbsA_81:
  st64b x0, [x29]
L_hbnA_81:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_82
L_hbsB_82:
  st64b x4, [x29]
L_hbnB_82:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_82
L_hbsA_82:
  st64b x0, [x29]
L_hbnA_82:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_83
L_hbsB_83:
  st64b x4, [x29]
L_hbnB_83:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_83
L_hbsA_83:
  st64b x0, [x29]
L_hbnA_83:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_84
L_hbsB_84:
  st64b x4, [x29]
L_hbnB_84:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_84
L_hbsA_84:
  st64b x0, [x29]
L_hbnA_84:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_85
L_hbsB_85:
  st64b x4, [x29]
L_hbnB_85:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_85
L_hbsA_85:
  st64b x0, [x29]
L_hbnA_85:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_86
L_hbsB_86:
  st64b x4, [x29]
L_hbnB_86:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_86
L_hbsA_86:
  st64b x0, [x29]
L_hbnA_86:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_87
L_hbsB_87:
  st64b x4, [x29]
L_hbnB_87:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_87
L_hbsA_87:
  st64b x0, [x29]
L_hbnA_87:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_88
L_hbsB_88:
  st64b x4, [x29]
L_hbnB_88:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_88
L_hbsA_88:
  st64b x0, [x29]
L_hbnA_88:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_89
L_hbsB_89:
  st64b x4, [x29]
L_hbnB_89:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_89
L_hbsA_89:
  st64b x0, [x29]
L_hbnA_89:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_90
L_hbsB_90:
  st64b x4, [x29]
L_hbnB_90:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_90
L_hbsA_90:
  st64b x0, [x29]
L_hbnA_90:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_91
L_hbsB_91:
  st64b x4, [x29]
L_hbnB_91:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_91
L_hbsA_91:
  st64b x0, [x29]
L_hbnA_91:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_92
L_hbsB_92:
  st64b x4, [x29]
L_hbnB_92:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_92
L_hbsA_92:
  st64b x0, [x29]
L_hbnA_92:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_93
L_hbsB_93:
  st64b x4, [x29]
L_hbnB_93:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_93
L_hbsA_93:
  st64b x0, [x29]
L_hbnA_93:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_94
L_hbsB_94:
  st64b x4, [x29]
L_hbnB_94:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_94
L_hbsA_94:
  st64b x0, [x29]
L_hbnA_94:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_95
L_hbsB_95:
  st64b x4, [x29]
L_hbnB_95:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_95
L_hbsA_95:
  st64b x0, [x29]
L_hbnA_95:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_96
L_hbsB_96:
  st64b x4, [x29]
L_hbnB_96:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_96
L_hbsA_96:
  st64b x0, [x29]
L_hbnA_96:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_97
L_hbsB_97:
  st64b x4, [x29]
L_hbnB_97:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_97
L_hbsA_97:
  st64b x0, [x29]
L_hbnA_97:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_98
L_hbsB_98:
  st64b x4, [x29]
L_hbnB_98:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_98
L_hbsA_98:
  st64b x0, [x29]
L_hbnA_98:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_99
L_hbsB_99:
  st64b x4, [x29]
L_hbnB_99:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_99
L_hbsA_99:
  st64b x0, [x29]
L_hbnA_99:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_100
L_hbsB_100:
  st64b x4, [x29]
L_hbnB_100:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_100
L_hbsA_100:
  st64b x0, [x29]
L_hbnA_100:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_101
L_hbsB_101:
  st64b x4, [x29]
L_hbnB_101:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_101
L_hbsA_101:
  st64b x0, [x29]
L_hbnA_101:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_102
L_hbsB_102:
  st64b x4, [x29]
L_hbnB_102:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_102
L_hbsA_102:
  st64b x0, [x29]
L_hbnA_102:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_103
L_hbsB_103:
  st64b x4, [x29]
L_hbnB_103:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_103
L_hbsA_103:
  st64b x0, [x29]
L_hbnA_103:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_104
L_hbsB_104:
  st64b x4, [x29]
L_hbnB_104:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_104
L_hbsA_104:
  st64b x0, [x29]
L_hbnA_104:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_105
L_hbsB_105:
  st64b x4, [x29]
L_hbnB_105:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_105
L_hbsA_105:
  st64b x0, [x29]
L_hbnA_105:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_106
L_hbsB_106:
  st64b x4, [x29]
L_hbnB_106:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_106
L_hbsA_106:
  st64b x0, [x29]
L_hbnA_106:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_107
L_hbsB_107:
  st64b x4, [x29]
L_hbnB_107:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_107
L_hbsA_107:
  st64b x0, [x29]
L_hbnA_107:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_108
L_hbsB_108:
  st64b x4, [x29]
L_hbnB_108:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_108
L_hbsA_108:
  st64b x0, [x29]
L_hbnA_108:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_109
L_hbsB_109:
  st64b x4, [x29]
L_hbnB_109:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_109
L_hbsA_109:
  st64b x0, [x29]
L_hbnA_109:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_110
L_hbsB_110:
  st64b x4, [x29]
L_hbnB_110:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_110
L_hbsA_110:
  st64b x0, [x29]
L_hbnA_110:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_111
L_hbsB_111:
  st64b x4, [x29]
L_hbnB_111:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_111
L_hbsA_111:
  st64b x0, [x29]
L_hbnA_111:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_112
L_hbsB_112:
  st64b x4, [x29]
L_hbnB_112:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_112
L_hbsA_112:
  st64b x0, [x29]
L_hbnA_112:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_113
L_hbsB_113:
  st64b x4, [x29]
L_hbnB_113:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_113
L_hbsA_113:
  st64b x0, [x29]
L_hbnA_113:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_114
L_hbsB_114:
  st64b x4, [x29]
L_hbnB_114:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_114
L_hbsA_114:
  st64b x0, [x29]
L_hbnA_114:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_115
L_hbsB_115:
  st64b x4, [x29]
L_hbnB_115:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_115
L_hbsA_115:
  st64b x0, [x29]
L_hbnA_115:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_116
L_hbsB_116:
  st64b x4, [x29]
L_hbnB_116:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_116
L_hbsA_116:
  st64b x0, [x29]
L_hbnA_116:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_117
L_hbsB_117:
  st64b x4, [x29]
L_hbnB_117:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_117
L_hbsA_117:
  st64b x0, [x29]
L_hbnA_117:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_118
L_hbsB_118:
  st64b x4, [x29]
L_hbnB_118:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_118
L_hbsA_118:
  st64b x0, [x29]
L_hbnA_118:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_119
L_hbsB_119:
  st64b x4, [x29]
L_hbnB_119:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_119
L_hbsA_119:
  st64b x0, [x29]
L_hbnA_119:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_120
L_hbsB_120:
  st64b x4, [x29]
L_hbnB_120:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_120
L_hbsA_120:
  st64b x0, [x29]
L_hbnA_120:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_121
L_hbsB_121:
  st64b x4, [x29]
L_hbnB_121:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_121
L_hbsA_121:
  st64b x0, [x29]
L_hbnA_121:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_122
L_hbsB_122:
  st64b x4, [x29]
L_hbnB_122:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_122
L_hbsA_122:
  st64b x0, [x29]
L_hbnA_122:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_123
L_hbsB_123:
  st64b x4, [x29]
L_hbnB_123:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_123
L_hbsA_123:
  st64b x0, [x29]
L_hbnA_123:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_124
L_hbsB_124:
  st64b x4, [x29]
L_hbnB_124:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_124
L_hbsA_124:
  st64b x0, [x29]
L_hbnA_124:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_125
L_hbsB_125:
  st64b x4, [x29]
L_hbnB_125:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_125
L_hbsA_125:
  st64b x0, [x29]
L_hbnA_125:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_126
L_hbsB_126:
  st64b x4, [x29]
L_hbnB_126:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_126
L_hbsA_126:
  st64b x0, [x29]
L_hbnA_126:
  ld64b x0, [x24]
  umulh x28, x4, x23
  add x29, x19, x28, lsl #6
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_127
L_hbsB_127:
  st64b x4, [x29]
L_hbnB_127:
  umulh x28, x0, x23
  add x29, x19, x28, lsl #6
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_127
L_hbsA_127:
  st64b x0, [x29]
L_hbnA_127:
  subs x27, x27, #1
  b.ne L_hb_p0
L_hb_done:
  mov x0, x26
  ldp x29, x30, [sp, #80]
  ldp x27, x28, [sp, #64]
  ldp x25, x26, [sp, #48]
  ldp x23, x24, [sp, #32]
  ldp x21, x22, [sp, #16]
  ldp x19, x20, [sp], #112
  ret
L_hboB_64:
  cmp x8, x4
  b.eq L_hbpB_64
  tbz x15, #63, L_hbsB_64
  bl L_hb_full_B
  b L_hbnB_64
L_hbpB_64:
  bl L_hb_v0_init_B
  b L_hbnB_64
L_hboA_64:
  cmp x4, x0
  b.eq L_hbpA_64
  tbz x11, #63, L_hbsA_64
  bl L_hb_full_A
  b L_hbnA_64
L_hbpA_64:
  bl L_hb_v0_init_A
  b L_hbnA_64
L_hboB_65:
  cmp x8, x4
  b.eq L_hbpB_65
  tbz x15, #63, L_hbsB_65
  bl L_hb_full_B
  b L_hbnB_65
L_hbpB_65:
  bl L_hb_v0_init_B
  b L_hbnB_65
L_hboA_65:
  cmp x4, x0
  b.eq L_hbpA_65
  tbz x11, #63, L_hbsA_65
  bl L_hb_full_A
  b L_hbnA_65
L_hbpA_65:
  bl L_hb_v0_init_A
  b L_hbnA_65
L_hboB_66:
  cmp x8, x4
  b.eq L_hbpB_66
  tbz x15, #63, L_hbsB_66
  bl L_hb_full_B
  b L_hbnB_66
L_hbpB_66:
  bl L_hb_v0_init_B
  b L_hbnB_66
L_hboA_66:
  cmp x4, x0
  b.eq L_hbpA_66
  tbz x11, #63, L_hbsA_66
  bl L_hb_full_A
  b L_hbnA_66
L_hbpA_66:
  bl L_hb_v0_init_A
  b L_hbnA_66
L_hboB_67:
  cmp x8, x4
  b.eq L_hbpB_67
  tbz x15, #63, L_hbsB_67
  bl L_hb_full_B
  b L_hbnB_67
L_hbpB_67:
  bl L_hb_v0_init_B
  b L_hbnB_67
L_hboA_67:
  cmp x4, x0
  b.eq L_hbpA_67
  tbz x11, #63, L_hbsA_67
  bl L_hb_full_A
  b L_hbnA_67
L_hbpA_67:
  bl L_hb_v0_init_A
  b L_hbnA_67
L_hboB_68:
  cmp x8, x4
  b.eq L_hbpB_68
  tbz x15, #63, L_hbsB_68
  bl L_hb_full_B
  b L_hbnB_68
L_hbpB_68:
  bl L_hb_v0_init_B
  b L_hbnB_68
L_hboA_68:
  cmp x4, x0
  b.eq L_hbpA_68
  tbz x11, #63, L_hbsA_68
  bl L_hb_full_A
  b L_hbnA_68
L_hbpA_68:
  bl L_hb_v0_init_A
  b L_hbnA_68
L_hboB_69:
  cmp x8, x4
  b.eq L_hbpB_69
  tbz x15, #63, L_hbsB_69
  bl L_hb_full_B
  b L_hbnB_69
L_hbpB_69:
  bl L_hb_v0_init_B
  b L_hbnB_69
L_hboA_69:
  cmp x4, x0
  b.eq L_hbpA_69
  tbz x11, #63, L_hbsA_69
  bl L_hb_full_A
  b L_hbnA_69
L_hbpA_69:
  bl L_hb_v0_init_A
  b L_hbnA_69
L_hboB_70:
  cmp x8, x4
  b.eq L_hbpB_70
  tbz x15, #63, L_hbsB_70
  bl L_hb_full_B
  b L_hbnB_70
L_hbpB_70:
  bl L_hb_v0_init_B
  b L_hbnB_70
L_hboA_70:
  cmp x4, x0
  b.eq L_hbpA_70
  tbz x11, #63, L_hbsA_70
  bl L_hb_full_A
  b L_hbnA_70
L_hbpA_70:
  bl L_hb_v0_init_A
  b L_hbnA_70
L_hboB_71:
  cmp x8, x4
  b.eq L_hbpB_71
  tbz x15, #63, L_hbsB_71
  bl L_hb_full_B
  b L_hbnB_71
L_hbpB_71:
  bl L_hb_v0_init_B
  b L_hbnB_71
L_hboA_71:
  cmp x4, x0
  b.eq L_hbpA_71
  tbz x11, #63, L_hbsA_71
  bl L_hb_full_A
  b L_hbnA_71
L_hbpA_71:
  bl L_hb_v0_init_A
  b L_hbnA_71
L_hboB_72:
  cmp x8, x4
  b.eq L_hbpB_72
  tbz x15, #63, L_hbsB_72
  bl L_hb_full_B
  b L_hbnB_72
L_hbpB_72:
  bl L_hb_v0_init_B
  b L_hbnB_72
L_hboA_72:
  cmp x4, x0
  b.eq L_hbpA_72
  tbz x11, #63, L_hbsA_72
  bl L_hb_full_A
  b L_hbnA_72
L_hbpA_72:
  bl L_hb_v0_init_A
  b L_hbnA_72
L_hboB_73:
  cmp x8, x4
  b.eq L_hbpB_73
  tbz x15, #63, L_hbsB_73
  bl L_hb_full_B
  b L_hbnB_73
L_hbpB_73:
  bl L_hb_v0_init_B
  b L_hbnB_73
L_hboA_73:
  cmp x4, x0
  b.eq L_hbpA_73
  tbz x11, #63, L_hbsA_73
  bl L_hb_full_A
  b L_hbnA_73
L_hbpA_73:
  bl L_hb_v0_init_A
  b L_hbnA_73
L_hboB_74:
  cmp x8, x4
  b.eq L_hbpB_74
  tbz x15, #63, L_hbsB_74
  bl L_hb_full_B
  b L_hbnB_74
L_hbpB_74:
  bl L_hb_v0_init_B
  b L_hbnB_74
L_hboA_74:
  cmp x4, x0
  b.eq L_hbpA_74
  tbz x11, #63, L_hbsA_74
  bl L_hb_full_A
  b L_hbnA_74
L_hbpA_74:
  bl L_hb_v0_init_A
  b L_hbnA_74
L_hboB_75:
  cmp x8, x4
  b.eq L_hbpB_75
  tbz x15, #63, L_hbsB_75
  bl L_hb_full_B
  b L_hbnB_75
L_hbpB_75:
  bl L_hb_v0_init_B
  b L_hbnB_75
L_hboA_75:
  cmp x4, x0
  b.eq L_hbpA_75
  tbz x11, #63, L_hbsA_75
  bl L_hb_full_A
  b L_hbnA_75
L_hbpA_75:
  bl L_hb_v0_init_A
  b L_hbnA_75
L_hboB_76:
  cmp x8, x4
  b.eq L_hbpB_76
  tbz x15, #63, L_hbsB_76
  bl L_hb_full_B
  b L_hbnB_76
L_hbpB_76:
  bl L_hb_v0_init_B
  b L_hbnB_76
L_hboA_76:
  cmp x4, x0
  b.eq L_hbpA_76
  tbz x11, #63, L_hbsA_76
  bl L_hb_full_A
  b L_hbnA_76
L_hbpA_76:
  bl L_hb_v0_init_A
  b L_hbnA_76
L_hboB_77:
  cmp x8, x4
  b.eq L_hbpB_77
  tbz x15, #63, L_hbsB_77
  bl L_hb_full_B
  b L_hbnB_77
L_hbpB_77:
  bl L_hb_v0_init_B
  b L_hbnB_77
L_hboA_77:
  cmp x4, x0
  b.eq L_hbpA_77
  tbz x11, #63, L_hbsA_77
  bl L_hb_full_A
  b L_hbnA_77
L_hbpA_77:
  bl L_hb_v0_init_A
  b L_hbnA_77
L_hboB_78:
  cmp x8, x4
  b.eq L_hbpB_78
  tbz x15, #63, L_hbsB_78
  bl L_hb_full_B
  b L_hbnB_78
L_hbpB_78:
  bl L_hb_v0_init_B
  b L_hbnB_78
L_hboA_78:
  cmp x4, x0
  b.eq L_hbpA_78
  tbz x11, #63, L_hbsA_78
  bl L_hb_full_A
  b L_hbnA_78
L_hbpA_78:
  bl L_hb_v0_init_A
  b L_hbnA_78
L_hboB_79:
  cmp x8, x4
  b.eq L_hbpB_79
  tbz x15, #63, L_hbsB_79
  bl L_hb_full_B
  b L_hbnB_79
L_hbpB_79:
  bl L_hb_v0_init_B
  b L_hbnB_79
L_hboA_79:
  cmp x4, x0
  b.eq L_hbpA_79
  tbz x11, #63, L_hbsA_79
  bl L_hb_full_A
  b L_hbnA_79
L_hbpA_79:
  bl L_hb_v0_init_A
  b L_hbnA_79
L_hboB_80:
  cmp x8, x4
  b.eq L_hbpB_80
  tbz x15, #63, L_hbsB_80
  bl L_hb_full_B
  b L_hbnB_80
L_hbpB_80:
  bl L_hb_v0_init_B
  b L_hbnB_80
L_hboA_80:
  cmp x4, x0
  b.eq L_hbpA_80
  tbz x11, #63, L_hbsA_80
  bl L_hb_full_A
  b L_hbnA_80
L_hbpA_80:
  bl L_hb_v0_init_A
  b L_hbnA_80
L_hboB_81:
  cmp x8, x4
  b.eq L_hbpB_81
  tbz x15, #63, L_hbsB_81
  bl L_hb_full_B
  b L_hbnB_81
L_hbpB_81:
  bl L_hb_v0_init_B
  b L_hbnB_81
L_hboA_81:
  cmp x4, x0
  b.eq L_hbpA_81
  tbz x11, #63, L_hbsA_81
  bl L_hb_full_A
  b L_hbnA_81
L_hbpA_81:
  bl L_hb_v0_init_A
  b L_hbnA_81
L_hboB_82:
  cmp x8, x4
  b.eq L_hbpB_82
  tbz x15, #63, L_hbsB_82
  bl L_hb_full_B
  b L_hbnB_82
L_hbpB_82:
  bl L_hb_v0_init_B
  b L_hbnB_82
L_hboA_82:
  cmp x4, x0
  b.eq L_hbpA_82
  tbz x11, #63, L_hbsA_82
  bl L_hb_full_A
  b L_hbnA_82
L_hbpA_82:
  bl L_hb_v0_init_A
  b L_hbnA_82
L_hboB_83:
  cmp x8, x4
  b.eq L_hbpB_83
  tbz x15, #63, L_hbsB_83
  bl L_hb_full_B
  b L_hbnB_83
L_hbpB_83:
  bl L_hb_v0_init_B
  b L_hbnB_83
L_hboA_83:
  cmp x4, x0
  b.eq L_hbpA_83
  tbz x11, #63, L_hbsA_83
  bl L_hb_full_A
  b L_hbnA_83
L_hbpA_83:
  bl L_hb_v0_init_A
  b L_hbnA_83
L_hboB_84:
  cmp x8, x4
  b.eq L_hbpB_84
  tbz x15, #63, L_hbsB_84
  bl L_hb_full_B
  b L_hbnB_84
L_hbpB_84:
  bl L_hb_v0_init_B
  b L_hbnB_84
L_hboA_84:
  cmp x4, x0
  b.eq L_hbpA_84
  tbz x11, #63, L_hbsA_84
  bl L_hb_full_A
  b L_hbnA_84
L_hbpA_84:
  bl L_hb_v0_init_A
  b L_hbnA_84
L_hboB_85:
  cmp x8, x4
  b.eq L_hbpB_85
  tbz x15, #63, L_hbsB_85
  bl L_hb_full_B
  b L_hbnB_85
L_hbpB_85:
  bl L_hb_v0_init_B
  b L_hbnB_85
L_hboA_85:
  cmp x4, x0
  b.eq L_hbpA_85
  tbz x11, #63, L_hbsA_85
  bl L_hb_full_A
  b L_hbnA_85
L_hbpA_85:
  bl L_hb_v0_init_A
  b L_hbnA_85
L_hboB_86:
  cmp x8, x4
  b.eq L_hbpB_86
  tbz x15, #63, L_hbsB_86
  bl L_hb_full_B
  b L_hbnB_86
L_hbpB_86:
  bl L_hb_v0_init_B
  b L_hbnB_86
L_hboA_86:
  cmp x4, x0
  b.eq L_hbpA_86
  tbz x11, #63, L_hbsA_86
  bl L_hb_full_A
  b L_hbnA_86
L_hbpA_86:
  bl L_hb_v0_init_A
  b L_hbnA_86
L_hboB_87:
  cmp x8, x4
  b.eq L_hbpB_87
  tbz x15, #63, L_hbsB_87
  bl L_hb_full_B
  b L_hbnB_87
L_hbpB_87:
  bl L_hb_v0_init_B
  b L_hbnB_87
L_hboA_87:
  cmp x4, x0
  b.eq L_hbpA_87
  tbz x11, #63, L_hbsA_87
  bl L_hb_full_A
  b L_hbnA_87
L_hbpA_87:
  bl L_hb_v0_init_A
  b L_hbnA_87
L_hboB_88:
  cmp x8, x4
  b.eq L_hbpB_88
  tbz x15, #63, L_hbsB_88
  bl L_hb_full_B
  b L_hbnB_88
L_hbpB_88:
  bl L_hb_v0_init_B
  b L_hbnB_88
L_hboA_88:
  cmp x4, x0
  b.eq L_hbpA_88
  tbz x11, #63, L_hbsA_88
  bl L_hb_full_A
  b L_hbnA_88
L_hbpA_88:
  bl L_hb_v0_init_A
  b L_hbnA_88
L_hboB_89:
  cmp x8, x4
  b.eq L_hbpB_89
  tbz x15, #63, L_hbsB_89
  bl L_hb_full_B
  b L_hbnB_89
L_hbpB_89:
  bl L_hb_v0_init_B
  b L_hbnB_89
L_hboA_89:
  cmp x4, x0
  b.eq L_hbpA_89
  tbz x11, #63, L_hbsA_89
  bl L_hb_full_A
  b L_hbnA_89
L_hbpA_89:
  bl L_hb_v0_init_A
  b L_hbnA_89
L_hboB_90:
  cmp x8, x4
  b.eq L_hbpB_90
  tbz x15, #63, L_hbsB_90
  bl L_hb_full_B
  b L_hbnB_90
L_hbpB_90:
  bl L_hb_v0_init_B
  b L_hbnB_90
L_hboA_90:
  cmp x4, x0
  b.eq L_hbpA_90
  tbz x11, #63, L_hbsA_90
  bl L_hb_full_A
  b L_hbnA_90
L_hbpA_90:
  bl L_hb_v0_init_A
  b L_hbnA_90
L_hboB_91:
  cmp x8, x4
  b.eq L_hbpB_91
  tbz x15, #63, L_hbsB_91
  bl L_hb_full_B
  b L_hbnB_91
L_hbpB_91:
  bl L_hb_v0_init_B
  b L_hbnB_91
L_hboA_91:
  cmp x4, x0
  b.eq L_hbpA_91
  tbz x11, #63, L_hbsA_91
  bl L_hb_full_A
  b L_hbnA_91
L_hbpA_91:
  bl L_hb_v0_init_A
  b L_hbnA_91
L_hboB_92:
  cmp x8, x4
  b.eq L_hbpB_92
  tbz x15, #63, L_hbsB_92
  bl L_hb_full_B
  b L_hbnB_92
L_hbpB_92:
  bl L_hb_v0_init_B
  b L_hbnB_92
L_hboA_92:
  cmp x4, x0
  b.eq L_hbpA_92
  tbz x11, #63, L_hbsA_92
  bl L_hb_full_A
  b L_hbnA_92
L_hbpA_92:
  bl L_hb_v0_init_A
  b L_hbnA_92
L_hboB_93:
  cmp x8, x4
  b.eq L_hbpB_93
  tbz x15, #63, L_hbsB_93
  bl L_hb_full_B
  b L_hbnB_93
L_hbpB_93:
  bl L_hb_v0_init_B
  b L_hbnB_93
L_hboA_93:
  cmp x4, x0
  b.eq L_hbpA_93
  tbz x11, #63, L_hbsA_93
  bl L_hb_full_A
  b L_hbnA_93
L_hbpA_93:
  bl L_hb_v0_init_A
  b L_hbnA_93
L_hboB_94:
  cmp x8, x4
  b.eq L_hbpB_94
  tbz x15, #63, L_hbsB_94
  bl L_hb_full_B
  b L_hbnB_94
L_hbpB_94:
  bl L_hb_v0_init_B
  b L_hbnB_94
L_hboA_94:
  cmp x4, x0
  b.eq L_hbpA_94
  tbz x11, #63, L_hbsA_94
  bl L_hb_full_A
  b L_hbnA_94
L_hbpA_94:
  bl L_hb_v0_init_A
  b L_hbnA_94
L_hboB_95:
  cmp x8, x4
  b.eq L_hbpB_95
  tbz x15, #63, L_hbsB_95
  bl L_hb_full_B
  b L_hbnB_95
L_hbpB_95:
  bl L_hb_v0_init_B
  b L_hbnB_95
L_hboA_95:
  cmp x4, x0
  b.eq L_hbpA_95
  tbz x11, #63, L_hbsA_95
  bl L_hb_full_A
  b L_hbnA_95
L_hbpA_95:
  bl L_hb_v0_init_A
  b L_hbnA_95
L_hboB_96:
  cmp x8, x4
  b.eq L_hbpB_96
  tbz x15, #63, L_hbsB_96
  bl L_hb_full_B
  b L_hbnB_96
L_hbpB_96:
  bl L_hb_v0_init_B
  b L_hbnB_96
L_hboA_96:
  cmp x4, x0
  b.eq L_hbpA_96
  tbz x11, #63, L_hbsA_96
  bl L_hb_full_A
  b L_hbnA_96
L_hbpA_96:
  bl L_hb_v0_init_A
  b L_hbnA_96
L_hboB_97:
  cmp x8, x4
  b.eq L_hbpB_97
  tbz x15, #63, L_hbsB_97
  bl L_hb_full_B
  b L_hbnB_97
L_hbpB_97:
  bl L_hb_v0_init_B
  b L_hbnB_97
L_hboA_97:
  cmp x4, x0
  b.eq L_hbpA_97
  tbz x11, #63, L_hbsA_97
  bl L_hb_full_A
  b L_hbnA_97
L_hbpA_97:
  bl L_hb_v0_init_A
  b L_hbnA_97
L_hboB_98:
  cmp x8, x4
  b.eq L_hbpB_98
  tbz x15, #63, L_hbsB_98
  bl L_hb_full_B
  b L_hbnB_98
L_hbpB_98:
  bl L_hb_v0_init_B
  b L_hbnB_98
L_hboA_98:
  cmp x4, x0
  b.eq L_hbpA_98
  tbz x11, #63, L_hbsA_98
  bl L_hb_full_A
  b L_hbnA_98
L_hbpA_98:
  bl L_hb_v0_init_A
  b L_hbnA_98
L_hboB_99:
  cmp x8, x4
  b.eq L_hbpB_99
  tbz x15, #63, L_hbsB_99
  bl L_hb_full_B
  b L_hbnB_99
L_hbpB_99:
  bl L_hb_v0_init_B
  b L_hbnB_99
L_hboA_99:
  cmp x4, x0
  b.eq L_hbpA_99
  tbz x11, #63, L_hbsA_99
  bl L_hb_full_A
  b L_hbnA_99
L_hbpA_99:
  bl L_hb_v0_init_A
  b L_hbnA_99
L_hboB_100:
  cmp x8, x4
  b.eq L_hbpB_100
  tbz x15, #63, L_hbsB_100
  bl L_hb_full_B
  b L_hbnB_100
L_hbpB_100:
  bl L_hb_v0_init_B
  b L_hbnB_100
L_hboA_100:
  cmp x4, x0
  b.eq L_hbpA_100
  tbz x11, #63, L_hbsA_100
  bl L_hb_full_A
  b L_hbnA_100
L_hbpA_100:
  bl L_hb_v0_init_A
  b L_hbnA_100
L_hboB_101:
  cmp x8, x4
  b.eq L_hbpB_101
  tbz x15, #63, L_hbsB_101
  bl L_hb_full_B
  b L_hbnB_101
L_hbpB_101:
  bl L_hb_v0_init_B
  b L_hbnB_101
L_hboA_101:
  cmp x4, x0
  b.eq L_hbpA_101
  tbz x11, #63, L_hbsA_101
  bl L_hb_full_A
  b L_hbnA_101
L_hbpA_101:
  bl L_hb_v0_init_A
  b L_hbnA_101
L_hboB_102:
  cmp x8, x4
  b.eq L_hbpB_102
  tbz x15, #63, L_hbsB_102
  bl L_hb_full_B
  b L_hbnB_102
L_hbpB_102:
  bl L_hb_v0_init_B
  b L_hbnB_102
L_hboA_102:
  cmp x4, x0
  b.eq L_hbpA_102
  tbz x11, #63, L_hbsA_102
  bl L_hb_full_A
  b L_hbnA_102
L_hbpA_102:
  bl L_hb_v0_init_A
  b L_hbnA_102
L_hboB_103:
  cmp x8, x4
  b.eq L_hbpB_103
  tbz x15, #63, L_hbsB_103
  bl L_hb_full_B
  b L_hbnB_103
L_hbpB_103:
  bl L_hb_v0_init_B
  b L_hbnB_103
L_hboA_103:
  cmp x4, x0
  b.eq L_hbpA_103
  tbz x11, #63, L_hbsA_103
  bl L_hb_full_A
  b L_hbnA_103
L_hbpA_103:
  bl L_hb_v0_init_A
  b L_hbnA_103
L_hboB_104:
  cmp x8, x4
  b.eq L_hbpB_104
  tbz x15, #63, L_hbsB_104
  bl L_hb_full_B
  b L_hbnB_104
L_hbpB_104:
  bl L_hb_v0_init_B
  b L_hbnB_104
L_hboA_104:
  cmp x4, x0
  b.eq L_hbpA_104
  tbz x11, #63, L_hbsA_104
  bl L_hb_full_A
  b L_hbnA_104
L_hbpA_104:
  bl L_hb_v0_init_A
  b L_hbnA_104
L_hboB_105:
  cmp x8, x4
  b.eq L_hbpB_105
  tbz x15, #63, L_hbsB_105
  bl L_hb_full_B
  b L_hbnB_105
L_hbpB_105:
  bl L_hb_v0_init_B
  b L_hbnB_105
L_hboA_105:
  cmp x4, x0
  b.eq L_hbpA_105
  tbz x11, #63, L_hbsA_105
  bl L_hb_full_A
  b L_hbnA_105
L_hbpA_105:
  bl L_hb_v0_init_A
  b L_hbnA_105
L_hboB_106:
  cmp x8, x4
  b.eq L_hbpB_106
  tbz x15, #63, L_hbsB_106
  bl L_hb_full_B
  b L_hbnB_106
L_hbpB_106:
  bl L_hb_v0_init_B
  b L_hbnB_106
L_hboA_106:
  cmp x4, x0
  b.eq L_hbpA_106
  tbz x11, #63, L_hbsA_106
  bl L_hb_full_A
  b L_hbnA_106
L_hbpA_106:
  bl L_hb_v0_init_A
  b L_hbnA_106
L_hboB_107:
  cmp x8, x4
  b.eq L_hbpB_107
  tbz x15, #63, L_hbsB_107
  bl L_hb_full_B
  b L_hbnB_107
L_hbpB_107:
  bl L_hb_v0_init_B
  b L_hbnB_107
L_hboA_107:
  cmp x4, x0
  b.eq L_hbpA_107
  tbz x11, #63, L_hbsA_107
  bl L_hb_full_A
  b L_hbnA_107
L_hbpA_107:
  bl L_hb_v0_init_A
  b L_hbnA_107
L_hboB_108:
  cmp x8, x4
  b.eq L_hbpB_108
  tbz x15, #63, L_hbsB_108
  bl L_hb_full_B
  b L_hbnB_108
L_hbpB_108:
  bl L_hb_v0_init_B
  b L_hbnB_108
L_hboA_108:
  cmp x4, x0
  b.eq L_hbpA_108
  tbz x11, #63, L_hbsA_108
  bl L_hb_full_A
  b L_hbnA_108
L_hbpA_108:
  bl L_hb_v0_init_A
  b L_hbnA_108
L_hboB_109:
  cmp x8, x4
  b.eq L_hbpB_109
  tbz x15, #63, L_hbsB_109
  bl L_hb_full_B
  b L_hbnB_109
L_hbpB_109:
  bl L_hb_v0_init_B
  b L_hbnB_109
L_hboA_109:
  cmp x4, x0
  b.eq L_hbpA_109
  tbz x11, #63, L_hbsA_109
  bl L_hb_full_A
  b L_hbnA_109
L_hbpA_109:
  bl L_hb_v0_init_A
  b L_hbnA_109
L_hboB_110:
  cmp x8, x4
  b.eq L_hbpB_110
  tbz x15, #63, L_hbsB_110
  bl L_hb_full_B
  b L_hbnB_110
L_hbpB_110:
  bl L_hb_v0_init_B
  b L_hbnB_110
L_hboA_110:
  cmp x4, x0
  b.eq L_hbpA_110
  tbz x11, #63, L_hbsA_110
  bl L_hb_full_A
  b L_hbnA_110
L_hbpA_110:
  bl L_hb_v0_init_A
  b L_hbnA_110
L_hboB_111:
  cmp x8, x4
  b.eq L_hbpB_111
  tbz x15, #63, L_hbsB_111
  bl L_hb_full_B
  b L_hbnB_111
L_hbpB_111:
  bl L_hb_v0_init_B
  b L_hbnB_111
L_hboA_111:
  cmp x4, x0
  b.eq L_hbpA_111
  tbz x11, #63, L_hbsA_111
  bl L_hb_full_A
  b L_hbnA_111
L_hbpA_111:
  bl L_hb_v0_init_A
  b L_hbnA_111
L_hboB_112:
  cmp x8, x4
  b.eq L_hbpB_112
  tbz x15, #63, L_hbsB_112
  bl L_hb_full_B
  b L_hbnB_112
L_hbpB_112:
  bl L_hb_v0_init_B
  b L_hbnB_112
L_hboA_112:
  cmp x4, x0
  b.eq L_hbpA_112
  tbz x11, #63, L_hbsA_112
  bl L_hb_full_A
  b L_hbnA_112
L_hbpA_112:
  bl L_hb_v0_init_A
  b L_hbnA_112
L_hboB_113:
  cmp x8, x4
  b.eq L_hbpB_113
  tbz x15, #63, L_hbsB_113
  bl L_hb_full_B
  b L_hbnB_113
L_hbpB_113:
  bl L_hb_v0_init_B
  b L_hbnB_113
L_hboA_113:
  cmp x4, x0
  b.eq L_hbpA_113
  tbz x11, #63, L_hbsA_113
  bl L_hb_full_A
  b L_hbnA_113
L_hbpA_113:
  bl L_hb_v0_init_A
  b L_hbnA_113
L_hboB_114:
  cmp x8, x4
  b.eq L_hbpB_114
  tbz x15, #63, L_hbsB_114
  bl L_hb_full_B
  b L_hbnB_114
L_hbpB_114:
  bl L_hb_v0_init_B
  b L_hbnB_114
L_hboA_114:
  cmp x4, x0
  b.eq L_hbpA_114
  tbz x11, #63, L_hbsA_114
  bl L_hb_full_A
  b L_hbnA_114
L_hbpA_114:
  bl L_hb_v0_init_A
  b L_hbnA_114
L_hboB_115:
  cmp x8, x4
  b.eq L_hbpB_115
  tbz x15, #63, L_hbsB_115
  bl L_hb_full_B
  b L_hbnB_115
L_hbpB_115:
  bl L_hb_v0_init_B
  b L_hbnB_115
L_hboA_115:
  cmp x4, x0
  b.eq L_hbpA_115
  tbz x11, #63, L_hbsA_115
  bl L_hb_full_A
  b L_hbnA_115
L_hbpA_115:
  bl L_hb_v0_init_A
  b L_hbnA_115
L_hboB_116:
  cmp x8, x4
  b.eq L_hbpB_116
  tbz x15, #63, L_hbsB_116
  bl L_hb_full_B
  b L_hbnB_116
L_hbpB_116:
  bl L_hb_v0_init_B
  b L_hbnB_116
L_hboA_116:
  cmp x4, x0
  b.eq L_hbpA_116
  tbz x11, #63, L_hbsA_116
  bl L_hb_full_A
  b L_hbnA_116
L_hbpA_116:
  bl L_hb_v0_init_A
  b L_hbnA_116
L_hboB_117:
  cmp x8, x4
  b.eq L_hbpB_117
  tbz x15, #63, L_hbsB_117
  bl L_hb_full_B
  b L_hbnB_117
L_hbpB_117:
  bl L_hb_v0_init_B
  b L_hbnB_117
L_hboA_117:
  cmp x4, x0
  b.eq L_hbpA_117
  tbz x11, #63, L_hbsA_117
  bl L_hb_full_A
  b L_hbnA_117
L_hbpA_117:
  bl L_hb_v0_init_A
  b L_hbnA_117
L_hboB_118:
  cmp x8, x4
  b.eq L_hbpB_118
  tbz x15, #63, L_hbsB_118
  bl L_hb_full_B
  b L_hbnB_118
L_hbpB_118:
  bl L_hb_v0_init_B
  b L_hbnB_118
L_hboA_118:
  cmp x4, x0
  b.eq L_hbpA_118
  tbz x11, #63, L_hbsA_118
  bl L_hb_full_A
  b L_hbnA_118
L_hbpA_118:
  bl L_hb_v0_init_A
  b L_hbnA_118
L_hboB_119:
  cmp x8, x4
  b.eq L_hbpB_119
  tbz x15, #63, L_hbsB_119
  bl L_hb_full_B
  b L_hbnB_119
L_hbpB_119:
  bl L_hb_v0_init_B
  b L_hbnB_119
L_hboA_119:
  cmp x4, x0
  b.eq L_hbpA_119
  tbz x11, #63, L_hbsA_119
  bl L_hb_full_A
  b L_hbnA_119
L_hbpA_119:
  bl L_hb_v0_init_A
  b L_hbnA_119
L_hboB_120:
  cmp x8, x4
  b.eq L_hbpB_120
  tbz x15, #63, L_hbsB_120
  bl L_hb_full_B
  b L_hbnB_120
L_hbpB_120:
  bl L_hb_v0_init_B
  b L_hbnB_120
L_hboA_120:
  cmp x4, x0
  b.eq L_hbpA_120
  tbz x11, #63, L_hbsA_120
  bl L_hb_full_A
  b L_hbnA_120
L_hbpA_120:
  bl L_hb_v0_init_A
  b L_hbnA_120
L_hboB_121:
  cmp x8, x4
  b.eq L_hbpB_121
  tbz x15, #63, L_hbsB_121
  bl L_hb_full_B
  b L_hbnB_121
L_hbpB_121:
  bl L_hb_v0_init_B
  b L_hbnB_121
L_hboA_121:
  cmp x4, x0
  b.eq L_hbpA_121
  tbz x11, #63, L_hbsA_121
  bl L_hb_full_A
  b L_hbnA_121
L_hbpA_121:
  bl L_hb_v0_init_A
  b L_hbnA_121
L_hboB_122:
  cmp x8, x4
  b.eq L_hbpB_122
  tbz x15, #63, L_hbsB_122
  bl L_hb_full_B
  b L_hbnB_122
L_hbpB_122:
  bl L_hb_v0_init_B
  b L_hbnB_122
L_hboA_122:
  cmp x4, x0
  b.eq L_hbpA_122
  tbz x11, #63, L_hbsA_122
  bl L_hb_full_A
  b L_hbnA_122
L_hbpA_122:
  bl L_hb_v0_init_A
  b L_hbnA_122
L_hboB_123:
  cmp x8, x4
  b.eq L_hbpB_123
  tbz x15, #63, L_hbsB_123
  bl L_hb_full_B
  b L_hbnB_123
L_hbpB_123:
  bl L_hb_v0_init_B
  b L_hbnB_123
L_hboA_123:
  cmp x4, x0
  b.eq L_hbpA_123
  tbz x11, #63, L_hbsA_123
  bl L_hb_full_A
  b L_hbnA_123
L_hbpA_123:
  bl L_hb_v0_init_A
  b L_hbnA_123
L_hboB_124:
  cmp x8, x4
  b.eq L_hbpB_124
  tbz x15, #63, L_hbsB_124
  bl L_hb_full_B
  b L_hbnB_124
L_hbpB_124:
  bl L_hb_v0_init_B
  b L_hbnB_124
L_hboA_124:
  cmp x4, x0
  b.eq L_hbpA_124
  tbz x11, #63, L_hbsA_124
  bl L_hb_full_A
  b L_hbnA_124
L_hbpA_124:
  bl L_hb_v0_init_A
  b L_hbnA_124
L_hboB_125:
  cmp x8, x4
  b.eq L_hbpB_125
  tbz x15, #63, L_hbsB_125
  bl L_hb_full_B
  b L_hbnB_125
L_hbpB_125:
  bl L_hb_v0_init_B
  b L_hbnB_125
L_hboA_125:
  cmp x4, x0
  b.eq L_hbpA_125
  tbz x11, #63, L_hbsA_125
  bl L_hb_full_A
  b L_hbnA_125
L_hbpA_125:
  bl L_hb_v0_init_A
  b L_hbnA_125
L_hboB_126:
  cmp x8, x4
  b.eq L_hbpB_126
  tbz x15, #63, L_hbsB_126
  bl L_hb_full_B
  b L_hbnB_126
L_hbpB_126:
  bl L_hb_v0_init_B
  b L_hbnB_126
L_hboA_126:
  cmp x4, x0
  b.eq L_hbpA_126
  tbz x11, #63, L_hbsA_126
  bl L_hb_full_A
  b L_hbnA_126
L_hbpA_126:
  bl L_hb_v0_init_A
  b L_hbnA_126
L_hboB_127:
  cmp x8, x4
  b.eq L_hbpB_127
  tbz x15, #63, L_hbsB_127
  bl L_hb_full_B
  b L_hbnB_127
L_hbpB_127:
  bl L_hb_v0_init_B
  b L_hbnB_127
L_hboA_127:
  cmp x4, x0
  b.eq L_hbpA_127
  tbz x11, #63, L_hbsA_127
  bl L_hb_full_A
  b L_hbnA_127
L_hbpA_127:
  bl L_hb_v0_init_A
  b L_hbnA_127
.globl L_hb_probe_A
L_hb_probe_A:
  cmp x4, x0
  b.eq L_hb_v0_init_A
.globl L_hb_c1_init_A
L_hb_c1_init_A:
  tbnz x11, #63, L_hb_full_A
  st64b x0, [x29]
  ret
.globl L_hb_full_A
L_hb_full_A:
  mov x16, #128
  cmp x8, x0
  b.eq L_hb_v1_A
L_hb_adv_A:
  subs x16, x16, #1
  b.eq L_hb_drop_A
  add x29, x29, #64
  cmp x29, x25
  csel x29, x19, x29, hs
  ld64b x4, [x29]
  tbz x7, #63, L_hb_ins0_A
  cmp x4, x0
  b.eq L_hb_v0_A
L_hb_chk1_A:
  tbz x11, #63, L_hb_ins1_A
  cmp x8, x0
  b.ne L_hb_adv_A
L_hb_v1_A:
  eor x17, x9, x1
  tst x17, #0x0FF00000
  b.ne L_hb_adv_A
L_hb_v1_s2_A:
  eor x17, x10, x2
  tst x17, #0x0FFFFFFF
  b.ne L_hb_adv_A
L_hb_v1_wr_A:
  str x16, [sp, #96]
  ldr x16, [x21]
  cmp x16, x22
  b.hs L_hb_v1_ret_A
  add x17, x20, x16, lsl #6
  stp x8, x9, [x17, #0]
  stp x10, x11, [x17, #16]
  stp x0, x1, [x17, #32]
  stp x2, x3, [x17, #48]
  add x16, x16, #1
  str x16, [x21]
L_hb_v1_ret_A:
  ldr x16, [sp, #96]
  b L_hb_adv_A
.globl L_hb_v0_init_A
L_hb_v0_init_A:
  eor x17, x5, x1
  tst x17, #0x0FF00000
  b.ne L_hb_c1_init_A
L_hb_v0i_s2_A:
  eor x17, x6, x2
  tst x17, #0x0FFFFFFF
  b.ne L_hb_c1_init_A
L_hb_v0i_wr_A:
  ldr x16, [x21]
  cmp x16, x22
  b.hs L_hb_c1_init_A
  add x17, x20, x16, lsl #6
  stp x4, x5, [x17, #0]
  stp x6, x7, [x17, #16]
  stp x0, x1, [x17, #32]
  stp x2, x3, [x17, #48]
  add x16, x16, #1
  str x16, [x21]
  b L_hb_c1_init_A
L_hb_v0_A:
  eor x17, x5, x1
  tst x17, #0x0FF00000
  b.ne L_hb_chk1_A
L_hb_v0_s2_A:
  eor x17, x6, x2
  tst x17, #0x0FFFFFFF
  b.ne L_hb_chk1_A
L_hb_v0_wr_A:
  str x16, [sp, #96]
  ldr x16, [x21]
  cmp x16, x22
  b.hs L_hb_v0_ret_A
  add x17, x20, x16, lsl #6
  stp x4, x5, [x17, #0]
  stp x6, x7, [x17, #16]
  stp x0, x1, [x17, #32]
  stp x2, x3, [x17, #48]
  add x16, x16, #1
  str x16, [x21]
L_hb_v0_ret_A:
  ldr x16, [sp, #96]
  b L_hb_chk1_A
L_hb_ins0_A:
  st64b x0, [x29]
  ret
L_hb_ins1_A:
  st64b x0, [x29]
  ret
L_hb_drop_A:
  add x26, x26, #1
  ret
.globl L_hb_probe_B
L_hb_probe_B:
  cmp x8, x4
  b.eq L_hb_v0_init_B
.globl L_hb_c1_init_B
L_hb_c1_init_B:
  tbnz x15, #63, L_hb_full_B
  st64b x4, [x29]
  ret
.globl L_hb_full_B
L_hb_full_B:
  mov x16, #128
  cmp x12, x4
  b.eq L_hb_v1_B
L_hb_adv_B:
  subs x16, x16, #1
  b.eq L_hb_drop_B
  add x29, x29, #64
  cmp x29, x25
  csel x29, x19, x29, hs
  ld64b x8, [x29]
  tbz x11, #63, L_hb_ins0_B
  cmp x8, x4
  b.eq L_hb_v0_B
L_hb_chk1_B:
  tbz x15, #63, L_hb_ins1_B
  cmp x12, x4
  b.ne L_hb_adv_B
L_hb_v1_B:
  eor x17, x13, x5
  tst x17, #0x0FF00000
  b.ne L_hb_adv_B
L_hb_v1_s2_B:
  eor x17, x14, x6
  tst x17, #0x0FFFFFFF
  b.ne L_hb_adv_B
L_hb_v1_wr_B:
  str x16, [sp, #96]
  ldr x16, [x21]
  cmp x16, x22
  b.hs L_hb_v1_ret_B
  add x17, x20, x16, lsl #6
  stp x12, x13, [x17, #0]
  stp x14, x15, [x17, #16]
  stp x4, x5, [x17, #32]
  stp x6, x7, [x17, #48]
  add x16, x16, #1
  str x16, [x21]
L_hb_v1_ret_B:
  ldr x16, [sp, #96]
  b L_hb_adv_B
.globl L_hb_v0_init_B
L_hb_v0_init_B:
  eor x17, x9, x5
  tst x17, #0x0FF00000
  b.ne L_hb_c1_init_B
L_hb_v0i_s2_B:
  eor x17, x10, x6
  tst x17, #0x0FFFFFFF
  b.ne L_hb_c1_init_B
L_hb_v0i_wr_B:
  ldr x16, [x21]
  cmp x16, x22
  b.hs L_hb_c1_init_B
  add x17, x20, x16, lsl #6
  stp x8, x9, [x17, #0]
  stp x10, x11, [x17, #16]
  stp x4, x5, [x17, #32]
  stp x6, x7, [x17, #48]
  add x16, x16, #1
  str x16, [x21]
  b L_hb_c1_init_B
L_hb_v0_B:
  eor x17, x9, x5
  tst x17, #0x0FF00000
  b.ne L_hb_chk1_B
L_hb_v0_s2_B:
  eor x17, x10, x6
  tst x17, #0x0FFFFFFF
  b.ne L_hb_chk1_B
L_hb_v0_wr_B:
  str x16, [sp, #96]
  ldr x16, [x21]
  cmp x16, x22
  b.hs L_hb_v0_ret_B
  add x17, x20, x16, lsl #6
  stp x8, x9, [x17, #0]
  stp x10, x11, [x17, #16]
  stp x4, x5, [x17, #32]
  stp x6, x7, [x17, #48]
  add x16, x16, #1
  str x16, [x21]
L_hb_v0_ret_B:
  ldr x16, [sp, #96]
  b L_hb_chk1_B
L_hb_ins0_B:
  st64b x4, [x29]
  ret
L_hb_ins1_B:
  st64b x4, [x29]
  ret
L_hb_drop_B:
  add x26, x26, #1
  ret
.globl drain_home_var_p256
drain_home_var_p256:
    stp x19, x20, [sp, #-112]!
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    stp x25, x26, [sp, #48]
    stp x27, x28, [sp, #64]
    stp x29, x30, [sp, #80]
    ldr x1, [x0, #8]
    ldp x19, x20, [x0, #32]
    ldp x21, x22, [x0, #48]
    add x24, x1, #0xC0
    ldr x25, [x1, #0x80]
    ld64b x0, [x24]
    mov x25, x0
    mov x26, #0
    movz x23, #0x03EC, lsl #48
    cbz x25, L_dhb_done
L_dhb_loop:
    ld64b x0, [x24]
    cmp x25, #1
    b.eq L_dhb_do_A
    umulh x28, x4, x23
    add x29, x19, x28, lsl #6
    ld64b x8, [x29]
    tbnz x11, #63, L_dhb_occ_B
    st64b x4, [x29]
L_dhb_next_B:
    sub x25, x25, #1
L_dhb_do_A:
    umulh x28, x0, x23
    add x29, x19, x28, lsl #6
    ld64b x4, [x29]
    tbnz x7, #63, L_dhb_occ_A
    st64b x0, [x29]
L_dhb_next_A:
    subs x25, x25, #1
    b.ne L_dhb_loop
L_dhb_done:
    mov x0, x26
    ldp x29, x30, [sp, #80]
    ldp x27, x28, [sp, #64]
    ldp x25, x26, [sp, #48]
    ldp x23, x24, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #112
    ret
L_dhb_occ_B:
    str x25, [sp, #104]
    add x25, x19, x23, lsl #6
    bl L_hb_probe_B
    ldr x25, [sp, #104]
    b L_dhb_next_B
L_dhb_occ_A:
    str x25, [sp, #104]
    add x25, x19, x23, lsl #6
    bl L_hb_probe_A
    ldr x25, [sp, #104]
    b L_dhb_next_A

# [Alien pure view (python) | 11 fns, 0 structs | 0 effectful]
# Alien semantics helpers used below
class _AlSym:  # an Alien symbol: interned by name, so == / is / case compare symbols by name (never equal to a string)
    __slots__ = ("name",)
    def __init__(self, name): self.name = name
    def __repr__(self): return self.name
_al_syms = {}
def sym(s): return _al_syms.setdefault(s, _AlSym(s))

# Return the environment key read once when the DEFER ring mode is chosen.
# local
def xa_acr_upb_data_forms():
    return [[sym("data"), "acr_d_env_uring_pbuf", "raw", "ALIEN_ACR_URING_PBUF="]]

# Return the provided-buffer-ring lifecycle routines: mode choice, setup, teardown and
# buffer return. Setup runs on the enabled ring owner under the shard lock.
# local
def xa_acr_upb_ring_routines():
    return [
        [
            sym("routine"),
            "rt_acr_upb_choose",
            None,
            sym("->"),
            [sym("i64")],
            [sym("attrs"), sym("noguard")],
            [
                sym("let"),
                [
                    [
                        sym("v"),
                        sym("i64"),
                        [
                            sym("call"),
                            "rt_acr_parse_env_u64",
                            [sym("val->i64"), [sym("data"), "acr_d_env_uring_pbuf"]],
                            21,
                            1,
                            0,
                            256
                        ]
                    ],
                    [sym("n"), sym("i64"), 2]
                ],
                [sym("if"), [sym("=="), sym("v"), 1], [sym("set!"), sym("v"), 256]],
                [
                    sym("while"),
                    [sym("<="), [sym("shl"), sym("n"), 1], sym("v")],
                    [sym("set!"), sym("n"), [sym("shl"), sym("n"), 1]]
                ],
                [
                    sym("store-rel"),
                    sym("i64"),
                    [sym("i64->ptr"), [sym("sym-addr"), "acr_uring_pbuf_on"]],
                    0,
                    [sym("if"), [sym("<"), sym("v"), 2], 0, sym("n")]
                ],
                [sym("ret"), 12801]
            ]
        ],
        [
            sym("routine"),
            "rt_acr_upb_setup",
            [[sym("r"), sym("i64")]],
            sym("->"),
            [sym("i64")],
            [sym("attrs"), sym("noguard")],
            [
                sym("let*"),
                [
                    [
                        sym("n"),
                        sym("i64"),
                        [sym("load-acq"), sym("i64"), [sym("i64->ptr"), [sym("sym-addr"), "acr_uring_pbuf_on"]], 0]
                    ],
                    [
                        sym("st"),
                        sym("i64"),
                        [sym("if"), [sym("<"), sym("n"), 2], 0, [sym("sys"), sym("mmap"), 0, 2105344, 3, 34, -1, 0]]
                    ]
                ],
                [sym("if"), [sym("or"), [sym("<="), sym("st"), 0], [sym("u>"), sym("st"), -4096]], [sym("ret"), 0]],
                [
                    sym("let"),
                    [
                        [sym("base"), sym("i64"), [sym("sys"), sym("mmap"), 0, [sym("shl"), sym("n"), 12], 3, 34, -1, 0]],
                        [sym("reg"), sym("i64"), [sym("ptr->i64"), [sym("alloca"), 40]]],
                        [sym("i"), sym("i64"), 0]
                    ],
                    [
                        sym("if"),
                        [sym("or"), [sym("<="), sym("base"), 0], [sym("u>"), sym("base"), -4096]],
                        [sym("progn"), [sym("sys-void"), sym("munmap"), sym("st"), 2105344], [sym("ret"), 0]]
                    ],
                    [
                        sym("while"),
                        [sym("<"), sym("i"), sym("n")],
                        [
                            sym("let"),
                            [[sym("e"), sym("i64"), [sym("+"), sym("st"), [sym("shl"), sym("i"), 4]]]],
                            [
                                sym("store"),
                                sym("i64"),
                                [sym("i64->ptr"), sym("e")],
                                0,
                                [sym("+"), sym("base"), [sym("shl"), sym("i"), 12]]
                            ],
                            [sym("store"), sym("i32"), [sym("i64->ptr"), sym("e")], 8, [sym("trunc"), sym("i32"), 4096]],
                            [sym("store"), sym("i16"), [sym("i64->ptr"), sym("e")], 12, [sym("trunc"), sym("i16"), sym("i")]]
                        ],
                        [sym("set!"), sym("i"), [sym("+"), sym("i"), 1]]
                    ],
                    [
                        sym("store-rel"),
                        sym("i16"),
                        [sym("i64->ptr"), sym("st")],
                        14,
                        [sym("trunc"), sym("i16"), sym("n")]
                    ],
                    [sym("memset"), [sym("i64->ptr"), sym("reg")], 0, 40],
                    [sym("store"), sym("i64"), [sym("i64->ptr"), sym("reg")], 0, sym("st")],
                    [sym("store"), sym("i32"), [sym("i64->ptr"), sym("reg")], 8, [sym("trunc"), sym("i32"), sym("n")]],
                    [sym("store"), sym("i16"), [sym("i64->ptr"), sym("reg")], 12, [sym("trunc"), sym("i16"), 1]],
                    [
                        sym("if"),
                        [
                            sym("<"),
                            [
                                sym("call"),
                                "rt_acr_sys_io_uring_register",
                                [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 0],
                                22,
                                sym("reg"),
                                1
                            ],
                            0
                        ],
                        [
                            sym("progn"),
                            [sym("sys-void"), sym("munmap"), sym("base"), [sym("shl"), sym("n"), 12]],
                            [sym("sys-void"), sym("munmap"), sym("st"), 2105344],
                            [sym("ret"), 0]
                        ]
                    ],
                    [sym("store"), sym("i64"), [sym("i64->ptr"), sym("r")], 296, sym("base")],
                    [sym("store"), sym("i64"), [sym("i64->ptr"), sym("r")], 304, sym("n")],
                    [sym("store"), sym("i64"), [sym("i64->ptr"), sym("r")], 312, 0],
                    [sym("store"), sym("i64"), [sym("i64->ptr"), sym("r")], 288, sym("st")],
                    [sym("ret"), sym("n")]
                ]
            ]
        ],
        [
            sym("routine"),
            "rt_acr_upb_free",
            [[sym("r"), sym("i64")]],
            sym("->"),
            None,
            [sym("attrs"), sym("noguard")],
            [
                sym("let"),
                [[sym("st"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 288]]],
                [sym("if"), [sym("=="), sym("st"), 0], [sym("ret")]],
                [
                    sym("let"),
                    [[sym("reg"), sym("i64"), [sym("ptr->i64"), [sym("alloca"), 40]]]],
                    [sym("memset"), [sym("i64->ptr"), sym("reg")], 0, 40],
                    [sym("store"), sym("i16"), [sym("i64->ptr"), sym("reg")], 12, [sym("trunc"), sym("i16"), 1]],
                    [
                        sym("call"),
                        "rt_acr_sys_io_uring_register",
                        [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 0],
                        23,
                        sym("reg"),
                        1
                    ]
                ],
                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("r")], 288, 0],
                [
                    sym("sys-void"),
                    sym("munmap"),
                    [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 296],
                    [sym("shl"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 376], 12]
                ],
                [sym("sys-void"), sym("munmap"), sym("st"), 2105344]
            ]
        ],
        [
            sym("routine"),
            "rt_acr_upb_recycle_locked",
            [[sym("r"), sym("i64")], [sym("bid"), sym("i64")]],
            sym("->"),
            None,
            [sym("attrs"), sym("noguard")],
            [
                sym("let*"),
                [
                    [sym("ring"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 288]],
                    [sym("tail"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 304]],
                    [
                        sym("e"),
                        sym("i64"),
                        [
                            sym("+"),
                            sym("ring"),
                            [
                                sym("shl"),
                                [
                                    sym("and"),
                                    sym("tail"),
                                    [sym("-"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 376], 1]
                                ],
                                4
                            ]
                        ]
                    ]
                ],
                [
                    sym("store"),
                    sym("i64"),
                    [sym("i64->ptr"), sym("e")],
                    0,
                    [
                        sym("+"),
                        [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 296],
                        [sym("shl"), sym("bid"), 12]
                    ]
                ],
                [sym("store"), sym("i32"), [sym("i64->ptr"), sym("e")], 8, [sym("trunc"), sym("i32"), 4096]],
                [sym("store"), sym("i16"), [sym("i64->ptr"), sym("e")], 12, [sym("trunc"), sym("i16"), sym("bid")]],
                [sym("set!"), sym("tail"), [sym("and"), [sym("+"), sym("tail"), 1], 65535]],
                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("r")], 304, sym("tail")],
                [
                    sym("store-rel"),
                    sym("i16"),
                    [sym("i64->ptr"), sym("ring")],
                    14,
                    [sym("trunc"), sym("i16"), sym("tail")]
                ],
                [
                    sym("store"),
                    sym("i64"),
                    [sym("i64->ptr"), sym("r")],
                    344,
                    [sym("+"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 344], 1]
                ]
            ]
        ],
        [
            sym("routine"),
            "rt_acr_upb_ent",
            [[sym("r"), sym("i64")], [sym("fd"), sym("i64")]],
            sym("->"),
            [sym("i64")],
            [sym("attrs"), sym("noguard")],
            [
                sym("ret"),
                [
                    sym("+"),
                    [sym("+"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 288], 8192],
                    [sym("shl"), sym("fd"), 5]
                ]
            ]
        ],
        [
            sym("routine"),
            "rt_acr_upb_pinned",
            [[sym("sb"), sym("i64")], [sym("fd"), sym("i64")]],
            sym("->"),
            [sym("i64")],
            [sym("attrs"), sym("noguard")],
            [
                sym("if"),
                [
                    sym("or"),
                    [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("sb")], 64], 0],
                    [sym("u>="), sym("fd"), 65536]
                ],
                [sym("ret"), 0]
            ],
            [
                sym("let"),
                [[sym("r"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("sb")], 48]]],
                [
                    sym("if"),
                    [
                        sym("or"),
                        [sym("=="), sym("r"), 0],
                        [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 288], 0]
                    ],
                    [sym("ret"), 0]
                ],
                [
                    sym("let"),
                    [[sym("e"), sym("i64"), [sym("call"), "rt_acr_upb_ent", sym("r"), sym("fd")]]],
                    [
                        sym("ret"),
                        [
                            sym("if"),
                            [
                                sym("=="),
                                [
                                    sym("or"),
                                    [
                                        sym("or"),
                                        [sym("load"), sym("i64"), [sym("i64->ptr"), sym("e")], 0],
                                        [sym("load"), sym("i64"), [sym("i64->ptr"), sym("e")], 8]
                                    ],
                                    [sym("load"), sym("i64"), [sym("i64->ptr"), sym("e")], 24]
                                ],
                                0
                            ],
                            0,
                            1
                        ]
                    ]
                ]
            ]
        ]
    ]

# Return the SQE and stash routines: SQE construction for both op kinds, ordered stash
# append/drain, and the forget hook that discards a closing fd's state.
# local
def xa_acr_upb_stash_routines():
    return [
        [
            sym("routine"),
            "rt_acr_upb_sqe_locked",
            [[sym("r"), sym("i64")], [sym("id"), sym("i64")], [sym("w"), sym("i64")]],
            sym("->"),
            [sym("i64")],
            [sym("attrs"), sym("noguard")],
            [
                sym("if"),
                [sym("!="), [sym("load-acq"), sym("i64"), [sym("i64->ptr"), sym("r")], 216], 0],
                [sym("ret"), 0]
            ],
            [
                sym("if"),
                [sym("!="), [sym("and"), sym("id"), 2305843009213693952], 0],
                [
                    sym("progn"),
                    [
                        sym("if"),
                        [
                            sym("!="),
                            [
                                sym("load"),
                                sym("i64"),
                                [
                                    sym("i64->ptr"),
                                    [sym("call"), "rt_acr_upb_ent", sym("r"), [sym("-"), [sym("and"), sym("id"), 131071], 1]]
                                ],
                                0
                            ],
                            sym("id")
                        ],
                        [sym("ret"), 1]
                    ],
                    [
                        sym("store"),
                        sym("i64"),
                        [sym("i64->ptr"), sym("r")],
                        192,
                        [sym("+"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 192], 1]
                    ]
                ]
            ],
            [sym("tailcall"), "rt_acr_upb_put_sqe", sym("r"), sym("id"), sym("w")]
        ],
        [
            sym("routine"),
            "rt_acr_upb_put_sqe",
            [[sym("r"), sym("i64")], [sym("id"), sym("i64")], [sym("w"), sym("i64")]],
            sym("->"),
            [sym("i64")],
            [sym("attrs"), sym("noguard")],
            [
                sym("if"),
                [
                    sym("and"),
                    [
                        sym(">="),
                        [sym("call"), "rt_acr_uring_pending", sym("r")],
                        [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 88]
                    ],
                    [sym("=="), [sym("call"), "rt_acr_uring_flush_locked", sym("r")], 0]
                ],
                [sym("ret"), 0]
            ],
            [
                sym("let*"),
                [
                    [
                        sym("ms"),
                        sym("i64"),
                        [sym("if"), [sym("!="), [sym("and"), sym("id"), 2305843009213693952], 0], 1, 0]
                    ],
                    [
                        sym("st"),
                        sym("ptr"),
                        [sym("i64->ptr"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 64]]
                    ],
                    [sym("tail"), sym("i64"), [sym("zext"), sym("i64"), [sym("load"), sym("i32"), sym("st"), 0]]],
                    [
                        sym("slot"),
                        sym("i64"),
                        [sym("and"), sym("tail"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 80]]
                    ],
                    [
                        sym("p"),
                        sym("ptr"),
                        [
                            sym("i64->ptr"),
                            [sym("+"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 24], [sym("shl"), sym("slot"), 6]]
                        ]
                    ]
                ],
                [
                    sym("store"),
                    sym("i64"),
                    sym("p"),
                    0,
                    [
                        sym("or"),
                        [sym("if"), [sym("!="), sym("ms"), 0], 204827, 26],
                        [sym("shl"), [sym("-"), [sym("and"), sym("id"), 131071], 1], 32]
                    ]
                ],
                [sym("store"), sym("i64"), sym("p"), 8, 0],
                [
                    sym("store"),
                    sym("i64"),
                    sym("p"),
                    16,
                    [
                        sym("if"),
                        [sym("!="), sym("ms"), 0],
                        0,
                        [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 184]
                    ]
                ],
                [
                    sym("store"),
                    sym("i64"),
                    sym("p"),
                    24,
                    [
                        sym("if"),
                        [sym("!="), sym("ms"), 0],
                        0,
                        [sym("or"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 192], [sym("shl"), 16384, 32]]
                    ]
                ],
                [sym("store"), sym("i64"), sym("p"), 32, sym("id")],
                [sym("store"), sym("i64"), sym("p"), 40, sym("ms")],
                [sym("store"), sym("i64"), sym("p"), 48, 0],
                [sym("store"), sym("i64"), sym("p"), 56, 0],
                [
                    sym("store"),
                    sym("i32"),
                    [
                        sym("i64->ptr"),
                        [sym("+"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 72], [sym("shl"), sym("slot"), 2]]
                    ],
                    0,
                    [sym("trunc"), sym("i32"), sym("slot")]
                ],
                [sym("store-rel"), sym("i32"), sym("st"), 0, [sym("trunc"), sym("i32"), [sym("+"), sym("tail"), 1]]],
                [
                    sym("let"),
                    [[sym("off"), sym("i64"), [sym("if"), [sym("!="), sym("ms"), 0], 320, 328]]],
                    [
                        sym("store"),
                        sym("i64"),
                        [sym("i64->ptr"), sym("r")],
                        sym("off"),
                        [sym("+"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], sym("off")], 1]
                    ]
                ],
                [sym("ret"), 1]
            ]
        ],
        [
            sym("routine"),
            "rt_acr_upb_push_locked",
            [[sym("r"), sym("i64")], [sym("e"), sym("i64")], [sym("bid"), sym("i64")], [sym("n"), sym("i64")]],
            sym("->"),
            None,
            [sym("attrs"), sym("noguard")],
            [
                sym("let*"),
                [
                    [
                        sym("meta"),
                        sym("i64"),
                        [sym("+"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 288], 4096]
                    ],
                    [sym("m"), sym("i64"), [sym("+"), sym("meta"), [sym("shl"), sym("bid"), 3]]],
                    [
                        sym("tail"),
                        sym("i64"),
                        [sym("zext"), sym("i64"), [sym("load"), sym("i32"), [sym("i64->ptr"), sym("e")], 12]]
                    ]
                ],
                [sym("store"), sym("i32"), [sym("i64->ptr"), sym("m")], 0, [sym("trunc"), sym("i32"), 0]],
                [sym("store"), sym("i32"), [sym("i64->ptr"), sym("m")], 4, [sym("trunc"), sym("i32"), sym("n")]],
                [
                    sym("if"),
                    [sym("!="), sym("tail"), 0],
                    [
                        sym("store"),
                        sym("i32"),
                        [sym("i64->ptr"), [sym("+"), sym("meta"), [sym("shl"), [sym("-"), sym("tail"), 1], 3]]],
                        0,
                        [sym("trunc"), sym("i32"), [sym("+"), sym("bid"), 1]]
                    ],
                    [
                        sym("store"),
                        sym("i32"),
                        [sym("i64->ptr"), sym("e")],
                        8,
                        [sym("trunc"), sym("i32"), [sym("+"), sym("bid"), 1]]
                    ]
                ],
                [
                    sym("store"),
                    sym("i32"),
                    [sym("i64->ptr"), sym("e")],
                    12,
                    [sym("trunc"), sym("i32"), [sym("+"), sym("bid"), 1]]
                ]
            ]
        ],
        [
            sym("routine"),
            "rt_acr_upb_take_locked",
            [[sym("r"), sym("i64")], [sym("e"), sym("i64")], [sym("dst"), sym("i64")], [sym("max"), sym("i64")]],
            sym("->"),
            [sym("i64")],
            [sym("attrs"), sym("noguard")],
            [
                sym("let"),
                [
                    [sym("got"), sym("i64"), 0],
                    [
                        sym("meta"),
                        sym("i64"),
                        [sym("+"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 288], 4096]
                    ],
                    [sym("base"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 296]]
                ],
                [
                    sym("while"),
                    [
                        sym("and"),
                        [sym("<"), sym("got"), sym("max")],
                        [
                            sym("!="),
                            [sym("load"), sym("i32"), [sym("i64->ptr"), sym("e")], 8],
                            [sym("trunc"), sym("i32"), 0]
                        ]
                    ],
                    [
                        sym("let*"),
                        [
                            [
                                sym("bid"),
                                sym("i64"),
                                [sym("-"), [sym("zext"), sym("i64"), [sym("load"), sym("i32"), [sym("i64->ptr"), sym("e")], 8]], 1]
                            ],
                            [sym("m"), sym("i64"), [sym("+"), sym("meta"), [sym("shl"), sym("bid"), 3]]],
                            [sym("off"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("e")], 16]],
                            [
                                sym("left"),
                                sym("i64"),
                                [
                                    sym("-"),
                                    [sym("zext"), sym("i64"), [sym("load"), sym("i32"), [sym("i64->ptr"), sym("m")], 4]],
                                    sym("off")
                                ]
                            ],
                            [
                                sym("k"),
                                sym("i64"),
                                [
                                    sym("if"),
                                    [sym(">"), sym("left"), [sym("-"), sym("max"), sym("got")]],
                                    [sym("-"), sym("max"), sym("got")],
                                    sym("left")
                                ]
                            ]
                        ],
                        [
                            sym("if"),
                            [sym(">"), sym("k"), 0],
                            [
                                sym("memcpy"),
                                [sym("i64->ptr"), [sym("+"), sym("dst"), sym("got")]],
                                [sym("i64->ptr"), [sym("+"), [sym("+"), sym("base"), [sym("shl"), sym("bid"), 12]], sym("off")]],
                                sym("k")
                            ]
                        ],
                        [sym("set!"), sym("got"), [sym("+"), sym("got"), sym("k")]],
                        [
                            sym("if"),
                            [sym("=="), sym("k"), sym("left")],
                            [
                                sym("progn"),
                                [
                                    sym("store"),
                                    sym("i32"),
                                    [sym("i64->ptr"), sym("e")],
                                    8,
                                    [sym("load"), sym("i32"), [sym("i64->ptr"), sym("m")], 0]
                                ],
                                [
                                    sym("if"),
                                    [
                                        sym("=="),
                                        [sym("load"), sym("i32"), [sym("i64->ptr"), sym("e")], 8],
                                        [sym("trunc"), sym("i32"), 0]
                                    ],
                                    [sym("store"), sym("i32"), [sym("i64->ptr"), sym("e")], 12, [sym("trunc"), sym("i32"), 0]]
                                ],
                                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("e")], 16, 0],
                                [sym("call-void"), "rt_acr_upb_recycle_locked", sym("r"), sym("bid")]
                            ],
                            [sym("store"), sym("i64"), [sym("i64->ptr"), sym("e")], 16, [sym("+"), sym("off"), sym("k")]]
                        ]
                    ]
                ],
                [sym("ret"), sym("got")]
            ]
        ],
        [
            sym("routine"),
            "rt_acr_upb_forget_locked",
            [[sym("sb"), sym("i64")], [sym("r"), sym("i64")], [sym("fd"), sym("i64")]],
            sym("->"),
            [sym("i64")],
            [sym("attrs"), sym("noguard")],
            [
                sym("if"),
                [
                    sym("or"),
                    [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 288], 0],
                    [sym("u>="), sym("fd"), 65536]
                ],
                [sym("ret"), 0]
            ],
            [
                sym("let*"),
                [
                    [sym("e"), sym("i64"), [sym("call"), "rt_acr_upb_ent", sym("r"), sym("fd")]],
                    [sym("id"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("e")], 0]],
                    [
                        sym("meta"),
                        sym("i64"),
                        [sym("+"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 288], 4096]
                    ]
                ],
                [
                    sym("while"),
                    [
                        sym("!="),
                        [sym("load"), sym("i32"), [sym("i64->ptr"), sym("e")], 8],
                        [sym("trunc"), sym("i32"), 0]
                    ],
                    [
                        sym("let"),
                        [
                            [
                                sym("bid"),
                                sym("i64"),
                                [sym("-"), [sym("zext"), sym("i64"), [sym("load"), sym("i32"), [sym("i64->ptr"), sym("e")], 8]], 1]
                            ]
                        ],
                        [
                            sym("store"),
                            sym("i32"),
                            [sym("i64->ptr"), sym("e")],
                            8,
                            [
                                sym("load"),
                                sym("i32"),
                                [sym("i64->ptr"), [sym("+"), sym("meta"), [sym("shl"), sym("bid"), 3]]],
                                0
                            ]
                        ],
                        [sym("call-void"), "rt_acr_upb_recycle_locked", sym("r"), sym("bid")]
                    ]
                ],
                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("e")], 0, 0],
                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("e")], 8, 0],
                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("e")], 16, 0],
                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("e")], 24, 0],
                [
                    sym("if"),
                    [sym("!="), sym("id"), 0],
                    [
                        sym("progn"),
                        [
                            sym("store"),
                            sym("i64"),
                            [sym("i64->ptr"), sym("r")],
                            208,
                            [sym("+"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 208], 1]
                        ],
                        [
                            sym("store"),
                            sym("i64"),
                            [sym("i64->ptr"), sym("r")],
                            360,
                            [sym("+"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 360], 1]
                        ],
                        [
                            sym("if"),
                            [sym("=="), [sym("call"), "rt_acr_uring_cancel_token_locked", sym("r"), sym("id")], 0],
                            [sym("ret"), 2]
                        ],
                        [sym("if"), [sym("!="), [sym("call"), "rt_acr_uring_local_p", sym("sb")], 0], [sym("ret"), 1]],
                        [
                            sym("store"),
                            sym("i64"),
                            [sym("i64->ptr"), sym("r")],
                            248,
                            [sym("+"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 248], 1]
                        ],
                        [sym("call-void"), "rt_acr_uring_kick", sym("sb")]
                    ]
                ],
                [sym("ret"), 0]
            ]
        ]
    ]

# Return the completion-side routines: multishot RECV and SEND CQE delivery, SEND
# cancellation and ring teardown. Each keeps kernel-visible memory reserved until it is safe.
# local
def xa_acr_upb_cqe_routines():
    return [
        [
            sym("routine"),
            "rt_acr_upb_ms_cqe_locked",
            [
                [sym("sb"), sym("i64")],
                [sym("r"), sym("i64")],
                [sym("id"), sym("i64")],
                [sym("res"), sym("i64")],
                [sym("flags"), sym("i64")],
                [sym("wake0"), sym("i64")]
            ],
            sym("->"),
            [sym("i64")],
            [sym("attrs"), sym("noguard")],
            [
                sym("let*"),
                [
                    [sym("fd"), sym("i64"), [sym("-"), [sym("and"), sym("id"), 131071], 1]],
                    [sym("e"), sym("i64"), [sym("call"), "rt_acr_upb_ent", sym("r"), sym("fd")]],
                    [sym("bid"), sym("i64"), [sym("and"), [sym("shr"), sym("flags"), 16], 65535]],
                    [
                        sym("buf"),
                        sym("i64"),
                        [
                            sym("if"),
                            [
                                sym("and"),
                                [sym("!="), [sym("and"), sym("flags"), 1], 0],
                                [sym("!="), sym("res"), -105],
                                [sym("u<"), sym("bid"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 376]]
                            ],
                            1,
                            0
                        ]
                    ]
                ],
                [
                    sym("if"),
                    [sym("!="), sym("buf"), 0],
                    [
                        sym("store"),
                        sym("i64"),
                        [sym("i64->ptr"), sym("r")],
                        336,
                        [sym("+"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 336], 1]
                    ]
                ],
                [
                    sym("if"),
                    [sym("!="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("e")], 0], sym("id")],
                    [
                        sym("progn"),
                        [
                            sym("if"),
                            [sym("!="), sym("buf"), 0],
                            [sym("call-void"), "rt_acr_upb_recycle_locked", sym("r"), sym("bid")]
                        ],
                        [sym("ret"), sym("wake0")]
                    ]
                ],
                [
                    sym("if"),
                    [sym("!="), sym("buf"), 0],
                    [
                        sym("if"),
                        [sym(">"), sym("res"), 0],
                        [sym("call-void"), "rt_acr_upb_push_locked", sym("r"), sym("e"), sym("bid"), sym("res")],
                        [sym("call-void"), "rt_acr_upb_recycle_locked", sym("r"), sym("bid")]
                    ]
                ],
                [
                    sym("if"),
                    [sym("=="), [sym("and"), sym("flags"), 2], 0],
                    [
                        sym("progn"),
                        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("e")], 0, 0],
                        [
                            sym("if"),
                            [sym("=="), sym("res"), -105],
                            [
                                sym("store"),
                                sym("i64"),
                                [sym("i64->ptr"), sym("r")],
                                352,
                                [sym("+"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 352], 1]
                            ]
                        ],
                        [
                            sym("if"),
                            [
                                sym("or"),
                                [sym("=="), sym("res"), 0],
                                [
                                    sym("and"),
                                    [sym("<"), sym("res"), 0],
                                    [sym("!="), sym("res"), -105],
                                    [sym("!="), sym("res"), -125]
                                ]
                            ],
                            [
                                sym("store"),
                                sym("i64"),
                                [sym("i64->ptr"), sym("e")],
                                24,
                                [sym("if"), [sym("=="), sym("res"), 0], 1, sym("res")]
                            ]
                        ]
                    ]
                ],
                [
                    sym("if"),
                    [sym(">"), sym("res"), 0],
                    [sym("store"), sym("i64"), [sym("i64->ptr"), sym("r")], 272, 1]
                ],
                [
                    sym("if"),
                    [sym("!="), [sym("and"), sym("flags"), 2], 0],
                    [
                        sym("store"),
                        sym("i64"),
                        [sym("i64->ptr"), sym("r")],
                        200,
                        [sym("+"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 200], 1]
                    ]
                ],
                [sym("tailcall"), "rt_acr_upb_deliver_locked", sym("sb"), sym("r"), sym("fd"), sym("wake0")]
            ]
        ],
        [
            sym("routine"),
            "rt_acr_upb_deliver_locked",
            [
                [sym("sb"), sym("i64")],
                [sym("r"), sym("i64")],
                [sym("fd"), sym("i64")],
                [sym("wake0"), sym("i64")]
            ],
            sym("->"),
            [sym("i64")],
            [sym("attrs"), sym("noguard")],
            [
                sym("let"),
                [
                    [sym("e"), sym("i64"), [sym("call"), "rt_acr_upb_ent", sym("r"), sym("fd")]],
                    [sym("wake"), sym("i64"), sym("wake0")]
                ],
                [
                    sym("let-mv"),
                    [[sym("c0"), sym("i64")], [sym("noff"), sym("i64")]],
                    [sym("call"), "rt_acr_reactor_fd_iter", [sym("+"), sym("sb"), 24], sym("fd")],
                    [
                        sym("let"),
                        [[sym("w"), sym("i64"), sym("c0")]],
                        [
                            sym("while"),
                            [sym("!="), sym("w"), 0],
                            [
                                sym("let"),
                                [
                                    [
                                        sym("n"),
                                        sym("i64"),
                                        [sym("load"), sym("i64"), [sym("i64->ptr"), [sym("+"), sym("w"), sym("noff")]], 0]
                                    ]
                                ],
                                [
                                    sym("if"),
                                    [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 112], 4],
                                    [
                                        sym("let"),
                                        [
                                            [
                                                sym("rc"),
                                                sym("i64"),
                                                [
                                                    sym("call"),
                                                    "rt_acr_upb_take_locked",
                                                    sym("r"),
                                                    sym("e"),
                                                    [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 184],
                                                    [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 192]
                                                ]
                                            ]
                                        ],
                                        [
                                            sym("if"),
                                            [sym("=="), sym("rc"), 0],
                                            [
                                                sym("let"),
                                                [[sym("end"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("e")], 24]]],
                                                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("e")], 24, 0],
                                                [
                                                    sym("set!"),
                                                    sym("rc"),
                                                    [
                                                        sym("if"),
                                                        [sym("=="), sym("end"), 1],
                                                        -2000,
                                                        [
                                                            sym("if"),
                                                            [sym("!="), sym("end"), 0],
                                                            sym("end"),
                                                            [sym("if"), [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("e")], 0], 0], -105, 0]
                                                        ]
                                                    ]
                                                ]
                                            ]
                                        ],
                                        [sym("if"), [sym("=="), sym("rc"), 0], [sym("ret"), sym("wake")]],
                                        [sym("call-void"), "rt_acr_reactor_unlink_locked", [sym("+"), sym("sb"), 24], sym("w")],
                                        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 48, sym("rc")],
                                        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 0, sym("wake")],
                                        [sym("set!"), sym("wake"), sym("w")]
                                    ]
                                ],
                                [sym("set!"), sym("w"), sym("n")]
                            ]
                        ]
                    ]
                ],
                [sym("ret"), sym("wake")]
            ]
        ],
        [
            sym("routine"),
            "rt_acr_upb_find_locked",
            [[sym("whd"), sym("i64")], [sym("r"), sym("i64")], [sym("fd"), sym("i64")], [sym("id"), sym("i64")]],
            sym("->"),
            [sym("i64")],
            [sym("attrs"), sym("noguard")],
            [
                sym("let-mv"),
                [[sym("c0"), sym("i64")], [sym("noff"), sym("i64")]],
                [sym("call"), "rt_acr_reactor_fd_iter", sym("whd"), sym("fd")],
                [
                    sym("let"),
                    [[sym("w"), sym("i64"), sym("c0")]],
                    [
                        sym("while"),
                        [sym("!="), sym("w"), 0],
                        [
                            sym("if"),
                            [
                                sym("and"),
                                [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 104], sym("id")],
                                [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 112], 3]
                            ],
                            [sym("ret"), sym("w")]
                        ],
                        [
                            sym("set!"),
                            sym("w"),
                            [sym("load"), sym("i64"), [sym("i64->ptr"), [sym("+"), sym("w"), sym("noff")]], 0]
                        ]
                    ]
                ]
            ],
            [
                sym("let"),
                [[sym("slot"), sym("i64"), [sym("+"), sym("r"), 312]]],
                [
                    sym("while"),
                    [sym("!="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("slot")], 0], 0],
                    [
                        sym("let"),
                        [[sym("w"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("slot")], 0]]],
                        [
                            sym("if"),
                            [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 104], sym("id")],
                            [
                                sym("progn"),
                                [
                                    sym("store"),
                                    sym("i64"),
                                    [sym("i64->ptr"), sym("slot")],
                                    0,
                                    [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 0]
                                ],
                                [sym("ret"), [sym("-"), 0, sym("w")]]
                            ]
                        ],
                        [sym("set!"), sym("slot"), sym("w")]
                    ]
                ]
            ],
            [sym("ret"), 0]
        ],
        [
            sym("routine"),
            "rt_acr_upb_cqe_locked",
            [
                [sym("sb"), sym("i64")],
                [sym("r"), sym("i64")],
                [sym("id"), sym("i64")],
                [sym("res"), sym("i64")],
                [sym("flags"), sym("i64")],
                [sym("wake0"), sym("i64")]
            ],
            sym("->"),
            [sym("i64")],
            [sym("attrs"), sym("noguard")],
            [
                sym("if"),
                [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 288], 0],
                [sym("ret"), sym("wake0")]
            ],
            [
                sym("if"),
                [sym("!="), [sym("and"), sym("id"), 2305843009213693952], 0],
                [
                    sym("tailcall"),
                    "rt_acr_upb_ms_cqe_locked",
                    sym("sb"),
                    sym("r"),
                    sym("id"),
                    sym("res"),
                    sym("flags"),
                    sym("wake0")
                ]
            ],
            [
                sym("store"),
                sym("i64"),
                [sym("i64->ptr"), sym("r")],
                368,
                [sym("-"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 368], 1]
            ],
            [
                sym("let*"),
                [
                    [sym("whd"), sym("i64"), [sym("+"), sym("sb"), 24]],
                    [
                        sym("w0"),
                        sym("i64"),
                        [
                            sym("call"),
                            "rt_acr_upb_find_locked",
                            sym("whd"),
                            sym("r"),
                            [sym("-"), [sym("and"), sym("id"), 131071], 1],
                            sym("id")
                        ]
                    ],
                    [sym("w"), sym("i64"), [sym("if"), [sym("<"), sym("w0"), 0], [sym("-"), 0, sym("w0")], sym("w0")]]
                ],
                [sym("if"), [sym("=="), sym("w"), 0], [sym("ret"), sym("wake0")]],
                [
                    sym("if"),
                    [sym(">"), sym("w0"), 0],
                    [sym("call-void"), "rt_acr_reactor_unlink_locked", sym("whd"), sym("w")]
                ],
                [
                    sym("store"),
                    sym("i64"),
                    [sym("i64->ptr"), sym("w")],
                    48,
                    [sym("if"), [sym("and"), [sym("<"), sym("w0"), 0], [sym("<="), sym("res"), 0]], -125, sym("res")]
                ],
                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 176, sym("flags")],
                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 0, sym("wake0")],
                [sym("ret"), sym("w")]
            ]
        ]
    ]

# Return the cancellation and teardown routines: reserved-waiter cancellation (oneshot ADDs and SEND
# ops), ring retirement, and the test counters. None releases memory the kernel may still touch.
# local
def xa_acr_upb_cancel_routines():
    return [
        [
            sym("routine"),
            "rt_acr_uring_cancel_locked",
            [[sym("sb"), sym("i64")], [sym("w"), sym("i64")], [sym("res"), sym("i64")]],
            sym("->"),
            None,
            [sym("attrs"), sym("noguard")],
            [
                sym("if"),
                [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 112], 3],
                [
                    sym("progn"),
                    [sym("call-void"), "rt_acr_upb_cancel_locked", sym("sb"), sym("w"), sym("res")],
                    [sym("ret")]
                ]
            ],
            [
                sym("let"),
                [[sym("id"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 104]]],
                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 48, sym("res")],
                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 104, [sym("xor"), sym("id"), -1]],
                [
                    sym("if"),
                    [sym(">"), sym("id"), 0],
                    [
                        sym("let"),
                        [[sym("r"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("sb")], 40]]],
                        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 72, 7],
                        [
                            sym("store"),
                            sym("i64"),
                            [sym("i64->ptr"), sym("w")],
                            0,
                            [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 144]
                        ],
                        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("r")], 144, sym("w")],
                        [sym("call-void"), "rt_acr_uring_queue_locked", sym("sb"), sym("w")]
                    ]
                ]
            ]
        ],
        [
            sym("routine"),
            "rt_acr_upb_cancel_locked",
            [[sym("sb"), sym("i64")], [sym("w"), sym("i64")], [sym("res"), sym("i64")]],
            sym("->"),
            None,
            [sym("attrs"), sym("noguard")],
            [
                sym("let"),
                [[sym("r"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("sb")], 48]]],
                [sym("if"), [sym("=="), sym("r"), 0], [sym("ret")]],
                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 160, 1],
                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 168, sym("res")],
                [
                    sym("store"),
                    sym("i64"),
                    [sym("i64->ptr"), sym("w")],
                    0,
                    [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 312]
                ],
                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("r")], 312, sym("w")],
                [
                    sym("store"),
                    sym("i64"),
                    [sym("i64->ptr"), sym("r")],
                    360,
                    [sym("+"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 360], 1]
                ],
                [
                    sym("call"),
                    "rt_acr_uring_cancel_token_locked",
                    sym("r"),
                    [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 104]
                ],
                [
                    sym("if"),
                    [sym("=="), [sym("call"), "rt_acr_uring_local_p", sym("sb")], 0],
                    [sym("call-void"), "rt_acr_uring_kick", sym("sb")]
                ]
            ]
        ],
        [
            sym("routine"),
            "rt_acr_upb_retire_locked",
            [[sym("sb"), sym("i64")], [sym("r"), sym("i64")], [sym("wake0"), sym("i64")]],
            sym("->"),
            [sym("i64")],
            [sym("attrs"), sym("noguard")],
            [
                sym("if"),
                [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 288], 0],
                [sym("ret"), sym("wake0")]
            ],
            [
                sym("let*"),
                [
                    [sym("whd"), sym("i64"), [sym("+"), sym("sb"), 24]],
                    [
                        sym("wake"),
                        sym("i64"),
                        [sym("call"), "rt_acr_uring_harvest_locked", sym("sb"), sym("r"), sym("wake0")]
                    ],
                    [sym("w"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("whd")], 0]]
                ],
                [
                    sym("while"),
                    [sym("!="), sym("w"), 0],
                    [
                        sym("let"),
                        [[sym("n"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 0]]],
                        [
                            sym("if"),
                            [sym(">="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 112], 3],
                            [
                                sym("let"),
                                [
                                    [
                                        sym("got"),
                                        sym("i64"),
                                        [
                                            sym("if"),
                                            [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 112], 3],
                                            0,
                                            [
                                                sym("call"),
                                                "rt_acr_upb_take_locked",
                                                sym("r"),
                                                [
                                                    sym("call"),
                                                    "rt_acr_upb_ent",
                                                    sym("r"),
                                                    [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 16]
                                                ],
                                                [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 184],
                                                [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 192]
                                            ]
                                        ]
                                    ]
                                ],
                                [sym("call-void"), "rt_acr_reactor_unlink_locked", sym("whd"), sym("w")],
                                [
                                    sym("store"),
                                    sym("i64"),
                                    [sym("i64->ptr"), sym("w")],
                                    48,
                                    [sym("if"), [sym(">"), sym("got"), 0], sym("got"), -1000]
                                ],
                                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 0, sym("wake")],
                                [sym("set!"), sym("wake"), sym("w")]
                            ]
                        ],
                        [sym("set!"), sym("w"), sym("n")]
                    ]
                ],
                [sym("set!"), sym("w"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 312]],
                [
                    sym("while"),
                    [sym("!="), sym("w"), 0],
                    [
                        sym("let"),
                        [[sym("n"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 0]]],
                        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 48, -125],
                        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 0, sym("wake")],
                        [sym("set!"), sym("wake"), sym("w")],
                        [sym("set!"), sym("w"), sym("n")]
                    ]
                ],
                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("r")], 312, 0],
                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("r")], 368, 0],
                [sym("call-void"), "rt_acr_upb_free", sym("r")],
                [sym("ret"), sym("wake")]
            ]
        ],
        [
            sym("routine"),
            "rt_acr_upb_test_stat",
            [[sym("which"), sym("i64")]],
            sym("->"),
            [sym("i64")],
            [sym("attrs"), sym("noguard")],
            [sym("if"), [sym("<"), sym("which"), 16], [sym("tailcall"), "rt_acr_uring_test_stat", sym("which")]],
            [
                sym("if"),
                [sym("=="), sym("which"), 25],
                [
                    sym("ret"),
                    [sym("load-acq"), sym("i64"), [sym("i64->ptr"), [sym("sym-addr"), "acr_uring_pbuf_on"]], 0]
                ]
            ],
            [
                sym("if"),
                [
                    sym("or"),
                    [sym("u>"), sym("which"), 24],
                    [
                        sym("=="),
                        [sym("load-acq"), sym("i64"), [sym("i64->ptr"), [sym("sym-addr"), "acr_reactor_inited"]], 0],
                        0
                    ]
                ],
                [sym("ret"), 0]
            ],
            [
                sym("let"),
                [
                    [
                        sym("ws"),
                        sym("i64"),
                        [sym("load-acq"), sym("i64"), [sym("i64->ptr"), [sym("sym-addr"), "acr_reactor_wshards"]], 0]
                    ],
                    [
                        sym("nw"),
                        sym("i64"),
                        [sym("load-acq"), sym("i64"), [sym("i64->ptr"), [sym("sym-addr"), "acr_reactor_nwshards"]], 0]
                    ],
                    [sym("i"), sym("i64"), 0],
                    [sym("n"), sym("i64"), 0]
                ],
                [
                    sym("while"),
                    [sym("and"), [sym("!="), sym("ws"), 0], [sym("<"), sym("i"), sym("nw")]],
                    [
                        sym("let"),
                        [[sym("sb"), sym("i64"), [sym("+"), sym("ws"), [sym("shl"), sym("i"), 7]]]],
                        [sym("call-void"), "rt_spin_lock", sym("sb")],
                        [
                            sym("let"),
                            [[sym("r"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("sb")], 48]]],
                            [
                                sym("if"),
                                [
                                    sym("and"),
                                    [sym("!="), sym("r"), 0],
                                    [sym("!="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 288], 0]
                                ],
                                [
                                    sym("set!"),
                                    sym("n"),
                                    [
                                        sym("+"),
                                        sym("n"),
                                        [
                                            sym("if"),
                                            [sym("=="), sym("which"), 16],
                                            1,
                                            [
                                                sym("load"),
                                                sym("i64"),
                                                [sym("i64->ptr"), sym("r")],
                                                [sym("+"), 320, [sym("shl"), [sym("-"), sym("which"), 17], 3]]
                                            ]
                                        ]
                                    ]
                                ]
                            ]
                        ],
                        [sym("call-void"), "rt_spin_unlock", sym("sb")]
                    ],
                    [sym("set!"), sym("i"), [sym("+"), sym("i"), 1]]
                ],
                [sym("ret"), sym("n")]
            ]
        ]
    ]

# Return the actor-side routines: routing, parking a reader or SEND waiter and the read
# hook. Every exit before a kernel op exists leaves the socket untouched for epoll.
# local
def xa_acr_upb_op_routines():
    return [
        [
            sym("routine"),
            "rt_acr_upb_begin",
            [[sym("fd"), sym("i64")]],
            sym("->"),
            [sym("i64")],
            [sym("attrs"), sym("noguard")],
            [sym("if"), [sym("u>="), sym("fd"), 65536], [sym("ret"), 0]],
            [sym("call-void"), "rt_acr_reactor_ensure"],
            [
                sym("let"),
                [[sym("sb"), sym("i64"), [sym("call"), "rt_acr_reactor_lock_route", sym("fd"), 1]]],
                [
                    sym("if"),
                    [sym("=="), [sym("call"), "rt_acr_uring_local_p", sym("sb")], 0],
                    [
                        sym("progn"),
                        [
                            sym("if"),
                            [sym("!="), [sym("call"), "rt_acr_upb_pinned", sym("sb"), sym("fd")], 0],
                            [sym("ret"), sym("sb")]
                        ],
                        [sym("call-void"), "rt_spin_unlock", sym("sb")],
                        [sym("ret"), 0]
                    ]
                ],
                [
                    sym("let"),
                    [[sym("r"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("sb")], 48]]],
                    [
                        sym("if"),
                        [
                            sym("or"),
                            [sym("=="), sym("r"), 0],
                            [sym("!="), [sym("load-acq"), sym("i64"), [sym("i64->ptr"), sym("r")], 216], 0],
                            [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 232], 0],
                            [sym("=="), [sym("and"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 240], 8192], 0]
                        ],
                        [
                            sym("progn"),
                            [
                                sym("if"),
                                [
                                    sym("and"),
                                    [sym("!="), sym("r"), 0],
                                    [sym("!="), [sym("call"), "rt_acr_upb_pinned", sym("sb"), sym("fd")], 0]
                                ],
                                [sym("ret"), sym("sb")]
                            ],
                            [sym("call-void"), "rt_spin_unlock", sym("sb")],
                            [sym("ret"), 0]
                        ]
                    ],
                    [
                        sym("if"),
                        [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 376], 0],
                        [
                            sym("let"),
                            [[sym("n"), sym("i64"), [sym("call"), "rt_acr_upb_setup", sym("r")]]],
                            [
                                sym("store"),
                                sym("i64"),
                                [sym("i64->ptr"), sym("r")],
                                376,
                                [sym("if"), [sym("=="), sym("n"), 0], -1, sym("n")]
                            ]
                        ]
                    ],
                    [
                        sym("if"),
                        [sym("<="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 376], 0],
                        [sym("progn"), [sym("call-void"), "rt_spin_unlock", sym("sb")], [sym("ret"), 0]]
                    ],
                    [sym("ret"), [sym("or"), sym("sb"), 1]]
                ]
            ]
        ],
        [
            sym("routine"),
            "rt_acr_upb_park",
            [[sym("sb"), sym("i64")], [sym("w"), sym("i64")]],
            sym("->"),
            [sym("i64")],
            [sym("attrs"), sym("noguard")],
            [
                sym("let*"),
                [
                    [sym("r"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("sb")], 48]],
                    [sym("act"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 40]],
                    [sym("dl"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 32]],
                    [
                        sym("op"),
                        sym("i64"),
                        [sym("if"), [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 112], 3], 1, 0]
                    ]
                ],
                [
                    sym("if"),
                    [sym("=="), [sym("load-acq"), sym("i64"), [sym("i64->ptr"), sym("act")], 192], 2],
                    [sym("progn"), [sym("call-void"), "rt_spin_unlock", sym("sb")], [sym("ret"), -4]]
                ],
                [
                    sym("if"),
                    [
                        sym("=="),
                        [
                            sym("call"),
                            "rt_acr_tcp_fd_live_p",
                            [sym("-"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 64], 1]
                        ],
                        0
                    ],
                    [sym("progn"), [sym("call-void"), "rt_spin_unlock", sym("sb")], [sym("ret"), -9]]
                ],
                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 48, 0],
                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 56, 0],
                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 72, 0],
                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 80, 0],
                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 88, 0],
                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 104, 0],
                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 160, 0],
                [
                    sym("if"),
                    [sym("!="), sym("op"), 0],
                    [
                        sym("let"),
                        [
                            [
                                sym("tok"),
                                sym("i64"),
                                [
                                    sym("call"),
                                    "rt_acr_upb_token_locked",
                                    sym("r"),
                                    [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 16],
                                    0
                                ]
                            ]
                        ],
                        [
                            sym("if"),
                            [sym("=="), sym("tok"), 0],
                            [sym("progn"), [sym("call-void"), "rt_spin_unlock", sym("sb")], [sym("ret"), -1000]]
                        ],
                        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 104, sym("tok")]
                    ]
                ],
                [sym("store-rel"), sym("i64"), [sym("i64->ptr"), sym("act")], 216, 0],
                [
                    sym("if"),
                    [
                        sym("and"),
                        [sym("!="), sym("dl"), 0],
                        [sym("<"), [sym("call"), "rt_acr_reactor_heap_push", sym("sb"), sym("w")], 0]
                    ],
                    [sym("progn"), [sym("call-void"), "rt_spin_unlock", sym("sb")], [sym("ret"), -12]]
                ],
                [
                    sym("if"),
                    [
                        sym("and"),
                        [sym("!="), sym("op"), 0],
                        [
                            sym("=="),
                            [
                                sym("call"),
                                "rt_acr_uring_enqueue_locked",
                                sym("r"),
                                [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 104],
                                sym("w")
                            ],
                            0
                        ]
                    ],
                    [
                        sym("progn"),
                        [sym("call-void"), "rt_acr_reactor_heap_remove", sym("sb"), sym("w")],
                        [sym("call-void"), "rt_spin_unlock", sym("sb")],
                        [sym("ret"), -1000]
                    ]
                ],
                [sym("call-void"), "rt_acr_reactor_link_locked", [sym("+"), sym("sb"), 24], sym("w")],
                [
                    sym("if"),
                    [sym("!="), sym("op"), 0],
                    [
                        sym("store"),
                        sym("i64"),
                        [sym("i64->ptr"), sym("r")],
                        368,
                        [sym("+"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 368], 1]
                    ]
                ],
                [
                    sym("call-void"),
                    "rt_acr_reactor_publish_wait",
                    sym("sb"),
                    [sym("load"), sym("i64"), [sym("i64->ptr"), sym("sb")], 64],
                    sym("dl"),
                    2
                ],
                [sym("call-void"), "rt_acr_park_wait_io", sym("act")],
                [
                    sym("while"),
                    [sym("=="), [sym("load-acq"), sym("i64"), [sym("i64->ptr"), sym("w")], 56], 0],
                    [sym("call-void"), "rt_acr_park_wait_io", sym("act")]
                ],
                [sym("ret"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 48]]
            ]
        ],
        [
            sym("routine"),
            "rt_acr_upb_token_locked",
            [[sym("r"), sym("i64")], [sym("fd"), sym("i64")], [sym("ms"), sym("i64")]],
            sym("->"),
            [sym("i64")],
            [sym("attrs"), sym("noguard")],
            [
                sym("let"),
                [[sym("gen"), sym("i64"), [sym("+"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 128], 1]]],
                [
                    sym("if"),
                    [sym(">="), sym("gen"), 17592186044416],
                    [sym("progn"), [sym("store-rel"), sym("i64"), [sym("i64->ptr"), sym("r")], 216, 1], [sym("ret"), 0]]
                ],
                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("r")], 128, sym("gen")],
                [
                    sym("ret"),
                    [
                        sym("or"),
                        [
                            sym("or"),
                            [sym("or"), 4611686018427387904, [sym("if"), [sym("!="), sym("ms"), 0], 2305843009213693952, 0]],
                            [sym("shl"), sym("gen"), 17]
                        ],
                        [sym("+"), sym("fd"), 1]
                    ]
                ]
            ]
        ],
        [
            sym("routine"),
            "rt_acr_upb_stream_p",
            [[sym("th"), sym("i64")]],
            sym("->"),
            [sym("i64")],
            [sym("attrs"), sym("noguard")],
            [
                sym("let"),
                [
                    [
                        sym("tbl"),
                        sym("i64"),
                        [sym("load-acq"), sym("i64"), [sym("i64->ptr"), [sym("sym-addr"), "acr_tcp_fd_tbl"]], 0]
                    ]
                ],
                [
                    sym("ret"),
                    [
                        sym("if"),
                        [
                            sym("and"),
                            [sym("!="), sym("tbl"), 0],
                            [
                                sym("=="),
                                [
                                    sym("load"),
                                    sym("i64"),
                                    [sym("i64->ptr"), [sym("+"), sym("tbl"), [sym("shl"), [sym("and"), sym("th"), 4095], 6]]],
                                    24
                                ],
                                1
                            ]
                        ],
                        1,
                        0
                    ]
                ]
            ]
        ],
        [
            sym("routine"),
            "rt_acr_upb_fill",
            [
                [sym("w"), sym("i64")],
                [sym("fd"), sym("i64")],
                [sym("th"), sym("i64")],
                [sym("op"), sym("i64")],
                [sym("rel"), sym("i64")],
                [sym("dl"), sym("i64")]
            ],
            sym("->"),
            None,
            [sym("attrs"), sym("noguard")],
            [
                sym("let"),
                [[sym("act"), sym("i64"), [sym("call"), "rt_acr_current_actor"]]],
                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 16, sym("fd")],
                [
                    sym("store"),
                    sym("i64"),
                    [sym("i64->ptr"), sym("w")],
                    24,
                    [sym("if"), [sym("=="), sym("op"), 27], 1, 4]
                ],
                [
                    sym("store"),
                    sym("i64"),
                    [sym("i64->ptr"), sym("w")],
                    32,
                    [sym("if"), [sym("!="), sym("rel"), 0], 1, sym("dl")]
                ],
                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 40, sym("act")],
                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 64, [sym("+"), sym("th"), 1]],
                [
                    sym("store"),
                    sym("i64"),
                    [sym("i64->ptr"), sym("w")],
                    112,
                    [sym("if"), [sym("=="), sym("op"), 27], 4, 3]
                ],
                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 144, sym("rel")],
                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 152, sym("op")],
                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 176, 0]
            ]
        ]
    ]

# Return the read routines: stash drain or RECV arm and park under the home shard lock, and the
# rt_acr_tcp_read hook that turns the result into an Alien string or hands over to epoll.
# local
def xa_acr_upb_read_routines():
    return [
        [
            sym("routine"),
            "rt_acr_upb_recv_locked",
            [
                [sym("sb"), sym("i64")],
                [sym("w"), sym("i64")],
                [sym("fd"), sym("i64")],
                [sym("local"), sym("i64")]
            ],
            sym("->"),
            [sym("i64")],
            [sym("attrs"), sym("noguard")],
            [
                sym("let*"),
                [
                    [sym("r"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("sb")], 48]],
                    [sym("e"), sym("i64"), [sym("call"), "rt_acr_upb_ent", sym("r"), sym("fd")]],
                    [
                        sym("got"),
                        sym("i64"),
                        [
                            sym("call"),
                            "rt_acr_upb_take_locked",
                            sym("r"),
                            sym("e"),
                            [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 184],
                            [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 192]
                        ]
                    ]
                ],
                [
                    sym("if"),
                    [sym(">"), sym("got"), 0],
                    [sym("progn"), [sym("call-void"), "rt_spin_unlock", sym("sb")], [sym("ret"), sym("got")]]
                ],
                [
                    sym("let"),
                    [[sym("end"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("e")], 24]]],
                    [
                        sym("if"),
                        [sym("!="), sym("end"), 0],
                        [
                            sym("progn"),
                            [sym("store"), sym("i64"), [sym("i64->ptr"), sym("e")], 24, 0],
                            [sym("call-void"), "rt_spin_unlock", sym("sb")],
                            [sym("ret"), [sym("if"), [sym("=="), sym("end"), 1], -2000, sym("end")]]
                        ]
                    ]
                ],
                [
                    sym("if"),
                    [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 32], -1],
                    [
                        sym("progn"),
                        [sym("call-void"), "rt_spin_unlock", sym("sb")],
                        [
                            sym("ret"),
                            [sym("if"), [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("e")], 0], 0], -1000, -11]
                        ]
                    ]
                ],
                [
                    sym("if"),
                    [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("e")], 0], 0],
                    [
                        sym("let"),
                        [
                            [
                                sym("tok"),
                                sym("i64"),
                                [
                                    sym("if"),
                                    [sym("=="), sym("local"), 0],
                                    0,
                                    [sym("call"), "rt_acr_upb_token_locked", sym("r"), sym("fd"), 1]
                                ]
                            ],
                            [sym("sp"), sym("i64"), [sym("call"), "rt_acr_reactor_fdst_ptr", sym("fd")]]
                        ],
                        [
                            sym("if"),
                            [
                                sym("or"),
                                [sym("=="), sym("tok"), 0],
                                [sym("=="), [sym("call"), "rt_acr_uring_enqueue_locked", sym("r"), sym("tok"), 0], 0]
                            ],
                            [sym("progn"), [sym("call-void"), "rt_spin_unlock", sym("sb")], [sym("ret"), -1000]]
                        ],
                        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("e")], 0, sym("tok")],
                        [
                            sym("if"),
                            [
                                sym("and"),
                                [sym("!="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("sp")], 24], 0],
                                [
                                    sym("=="),
                                    [sym("load"), sym("i64"), [sym("i64->ptr"), [sym("call"), "rt_acr_reactor_fdwt_ptr", sym("fd")]], 0],
                                    0
                                ]
                            ],
                            [
                                sym("let"),
                                [
                                    [sym("wid"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("sp")], 24]],
                                    [sym("armed"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("sp")], 48]]
                                ],
                                [sym("call-void"), "rt_acr_uring_unwatch_locked", sym("r"), sym("sp")],
                                [
                                    sym("if"),
                                    [sym("!="), sym("armed"), 0],
                                    [sym("call"), "rt_acr_uring_cancel_token_locked", sym("r"), sym("wid")]
                                ]
                            ]
                        ]
                    ]
                ],
                [
                    sym("if"),
                    [sym("=="), sym("local"), 0],
                    [
                        sym("progn"),
                        [
                            sym("call"),
                            "rt_acr_uring_cancel_token_locked",
                            sym("r"),
                            [sym("load"), sym("i64"), [sym("i64->ptr"), sym("e")], 0]
                        ],
                        [sym("call-void"), "rt_acr_uring_kick", sym("sb")]
                    ]
                ],
                [sym("tailcall"), "rt_acr_upb_park", sym("sb"), sym("w")]
            ]
        ],
        [
            sym("routine"),
            "rt_acr_upb_read",
            [
                [sym("th"), sym("i64")],
                [sym("fd"), sym("i64")],
                [sym("max_b"), sym("i64")],
                [sym("tmo_ms"), sym("i64")]
            ],
            sym("->"),
            [sym("val")],
            [
                sym("if"),
                [
                    sym("or"),
                    [
                        sym("=="),
                        [sym("load-acq"), sym("i64"), [sym("i64->ptr"), [sym("sym-addr"), "acr_uring_pbuf_on"]], 0],
                        0
                    ],
                    [sym("=="), [sym("call"), "rt_acr_upb_stream_p", sym("th")], 0]
                ],
                [sym("ret"), [sym("fix-word"), 0]]
            ],
            [
                sym("let"),
                [[sym("sbl"), sym("i64"), [sym("call"), "rt_acr_upb_begin", sym("fd")]]],
                [sym("if"), [sym("=="), sym("sbl"), 0], [sym("ret"), [sym("fix-word"), 0]]],
                [
                    sym("let*"),
                    [
                        [sym("w"), sym("i64"), [sym("ptr->i64"), [sym("alloca"), 208]]],
                        [sym("stg"), sym("i64"), [sym("ptr->i64"), [sym("alloca"), 4096]]],
                        [
                            sym("tslot"),
                            sym("i64"),
                            [
                                sym("+"),
                                [sym("load-acq"), sym("i64"), [sym("i64->ptr"), [sym("sym-addr"), "acr_tcp_fd_tbl"]], 0],
                                [sym("shl"), [sym("and"), sym("th"), 4095], 6]
                            ]
                        ],
                        [
                            sym("rel"),
                            sym("i64"),
                            [
                                sym("if"),
                                [sym(">"), sym("tmo_ms"), 0],
                                [sym("*"), [sym("if"), [sym(">"), sym("tmo_ms"), 86400000], 86400000, sym("tmo_ms")], 1000000],
                                0
                            ]
                        ]
                    ],
                    [sym("store"), sym("i64"), [sym("i64->ptr"), sym("tslot")], 16, 0],
                    [sym("call-void"), "rt_acr_upb_fill", sym("w"), sym("fd"), sym("th"), 27, sym("rel"), 0],
                    [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 184, sym("stg")],
                    [
                        sym("store"),
                        sym("i64"),
                        [sym("i64->ptr"), sym("w")],
                        192,
                        [sym("if"), [sym(">"), sym("max_b"), 4096], 4096, sym("max_b")]
                    ],
                    [
                        sym("if"),
                        [sym("=="), sym("tmo_ms"), 0],
                        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 32, -1]
                    ],
                    [
                        sym("if"),
                        [sym("and"), [sym("=="), [sym("and"), sym("sbl"), 1], 0], [sym("!="), sym("rel"), 0]],
                        [
                            sym("let"),
                            [[sym("now"), sym("i64"), [sym("call"), "rt_w1s_now_ns"]]],
                            [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 144, 0],
                            [
                                sym("store"),
                                sym("i64"),
                                [sym("i64->ptr"), sym("w")],
                                32,
                                [sym("if"), [sym("<"), sym("now"), 0], 1, [sym("+"), sym("now"), sym("rel")]]
                            ]
                        ]
                    ],
                    [
                        sym("let"),
                        [
                            [
                                sym("rc"),
                                sym("i64"),
                                [
                                    sym("call"),
                                    "rt_acr_upb_recv_locked",
                                    [sym("and"), sym("sbl"), -2],
                                    sym("w"),
                                    sym("fd"),
                                    [sym("and"), sym("sbl"), 1]
                                ]
                            ]
                        ],
                        [
                            sym("if"),
                            [sym("or"), [sym("=="), sym("rc"), -1000], [sym("=="), sym("rc"), -105]],
                            [sym("ret"), [sym("fix-word"), 0]]
                        ],
                        [
                            sym("if"),
                            [
                                sym("and"),
                                [sym("=="), sym("rc"), -2000],
                                [
                                    sym("!="),
                                    [sym("and"), [sym("load-acq"), sym("i64"), [sym("i64->ptr"), sym("tslot")], 8], 131072],
                                    0
                                ]
                            ],
                            [sym("set!"), sym("rc"), -1]
                        ],
                        [sym("call-void"), "rt_acr_tcp_fd_put", sym("th")],
                        [sym("if"), [sym("=="), sym("rc"), -2000], [sym("ret"), [sym("data"), "acr_d_reactor_empty"]]],
                        [sym("if"), [sym("<="), sym("rc"), 0], [sym("ret"), [None]]],
                        [
                            sym("let"),
                            [[sym("out"), sym("val"), [sym("call"), "rt_w1s_str_from_buf", sym("stg"), sym("rc")]]],
                            [sym("ret"), sym("out")]
                        ]
                    ]
                ]
            ]
        ]
    ]

# Return the SEND routines: staged chunk loop, the write hook and the synchronous tail
# that finishes a write whose ring retired mid-transfer without resending any byte.
# local
def xa_acr_upb_send_routines():
    return [
        [
            sym("routine"),
            "rt_acr_upb_send_loop",
            [
                [sym("sb"), sym("i64")],
                [sym("th"), sym("i64")],
                [sym("fd"), sym("i64")],
                [sym("data"), sym("val")],
                [sym("tmo_ms"), sym("i64")],
                [sym("stg"), sym("i64")]
            ],
            sym("->"),
            [sym("i64"), sym("i64")],
            [sym("attrs"), sym("noguard")],
            [
                sym("let*"),
                [
                    [
                        sym("slen"),
                        sym("i64"),
                        [sym("load"), sym("i64"), [sym("i64->ptr"), [sym("-"), [sym("val->i64"), sym("data")], 2]], 8]
                    ],
                    [sym("cap"), sym("i64"), [sym("if"), [sym(">"), sym("slen"), 4096], 65536, 4096]],
                    [sym("w"), sym("i64"), [sym("ptr->i64"), [sym("alloca"), 208]]],
                    [sym("lk"), sym("i64"), sym("sb")],
                    [sym("off"), sym("i64"), 0],
                    [sym("deadline"), sym("i64"), -1],
                    [sym("first"), sym("i64"), 1]
                ],
                [
                    sym("while"),
                    [sym("<"), sym("off"), sym("slen")],
                    [
                        sym("let"),
                        [
                            [
                                sym("chunk"),
                                sym("i64"),
                                [
                                    sym("if"),
                                    [sym(">"), [sym("-"), sym("slen"), sym("off")], sym("cap")],
                                    sym("cap"),
                                    [sym("-"), sym("slen"), sym("off")]
                                ]
                            ],
                            [sym("sent"), sym("i64"), 0]
                        ],
                        [
                            sym("memcpy"),
                            [sym("i64->ptr"), sym("stg")],
                            [
                                sym("i64->ptr"),
                                [sym("+"), [sym("+"), [sym("-"), [sym("val->i64"), sym("data")], 2], 16], sym("off")]
                            ],
                            sym("chunk")
                        ],
                        [
                            sym("while"),
                            [sym("<"), sym("sent"), sym("chunk")],
                            [
                                sym("let"),
                                [[sym("rel"), sym("i64"), 0], [sym("dl"), sym("i64"), 0]],
                                [
                                    sym("if"),
                                    [sym(">"), sym("tmo_ms"), 0],
                                    [
                                        sym("if"),
                                        [sym("!="), sym("first"), 0],
                                        [
                                            sym("set!"),
                                            sym("rel"),
                                            [sym("*"), [sym("if"), [sym(">"), sym("tmo_ms"), 86400000], 86400000, sym("tmo_ms")], 1000000]
                                        ],
                                        [
                                            sym("let-mv"),
                                            [[sym("d2"), sym("i64")], [sym("w2"), sym("i64")]],
                                            [sym("call"), "rt_acr_net_wait_dl", sym("deadline"), sym("tmo_ms")],
                                            [sym("set!"), sym("deadline"), sym("d2")],
                                            [sym("set!"), sym("dl"), sym("w2")]
                                        ]
                                    ]
                                ],
                                [sym("set!"), sym("first"), 0],
                                [sym("if"), [sym("<"), sym("dl"), 0], [sym("ret"), [sym("+"), sym("off"), sym("sent")], 1]],
                                [
                                    sym("if"),
                                    [sym("=="), sym("lk"), 0],
                                    [
                                        sym("let"),
                                        [[sym("b"), sym("i64"), [sym("call"), "rt_acr_upb_begin", sym("fd")]]],
                                        [
                                            sym("if"),
                                            [sym("=="), [sym("and"), sym("b"), 1], 0],
                                            [
                                                sym("progn"),
                                                [sym("if"), [sym("!="), sym("b"), 0], [sym("call-void"), "rt_spin_unlock", sym("b")]],
                                                [sym("ret"), [sym("+"), sym("off"), sym("sent")], 2]
                                            ]
                                        ],
                                        [sym("set!"), sym("lk"), [sym("and"), sym("b"), -2]]
                                    ]
                                ],
                                [sym("call-void"), "rt_acr_upb_fill", sym("w"), sym("fd"), sym("th"), 26, sym("rel"), sym("dl")],
                                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 184, [sym("+"), sym("stg"), sym("sent")]],
                                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 192, [sym("-"), sym("chunk"), sym("sent")]],
                                [
                                    sym("let"),
                                    [[sym("rc"), sym("i64"), [sym("call"), "rt_acr_upb_park", sym("lk"), sym("w")]]],
                                    [sym("set!"), sym("lk"), 0],
                                    [
                                        sym("if"),
                                        [
                                            sym("and"),
                                            [sym("!="), sym("rel"), 0],
                                            [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 144], 0]
                                        ],
                                        [sym("set!"), sym("deadline"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 32]]
                                    ],
                                    [sym("if"), [sym("=="), sym("rc"), -1000], [sym("ret"), [sym("+"), sym("off"), sym("sent")], 2]],
                                    [sym("if"), [sym("<="), sym("rc"), 0], [sym("ret"), [sym("+"), sym("off"), sym("sent")], 1]],
                                    [sym("set!"), sym("sent"), [sym("+"), sym("sent"), sym("rc")]]
                                ]
                            ]
                        ],
                        [sym("set!"), sym("off"), [sym("+"), sym("off"), sym("chunk")]]
                    ]
                ],
                [sym("ret"), sym("off"), 0]
            ]
        ],
        [
            sym("routine"),
            "rt_acr_upb_send_sync",
            [
                [sym("th"), sym("i64")],
                [sym("fd"), sym("i64")],
                [sym("data"), sym("val")],
                [sym("off0"), sym("i64")],
                [sym("tmo_ms"), sym("i64")]
            ],
            sym("->"),
            [sym("i64")],
            [sym("attrs"), sym("noguard")],
            [
                sym("let"),
                [
                    [
                        sym("slen"),
                        sym("i64"),
                        [sym("load"), sym("i64"), [sym("i64->ptr"), [sym("-"), [sym("val->i64"), sym("data")], 2]], 8]
                    ],
                    [sym("off"), sym("i64"), sym("off0")],
                    [sym("deadline"), sym("i64"), -1]
                ],
                [
                    sym("while"),
                    [sym("<"), sym("off"), sym("slen")],
                    [
                        sym("let*"),
                        [
                            [
                                sym("p"),
                                sym("i64"),
                                [sym("+"), [sym("+"), [sym("-"), [sym("val->i64"), sym("data")], 2], 16], sym("off")]
                            ],
                            [
                                sym("rc"),
                                sym("i64"),
                                [sym("sys"), sym("sendto"), sym("fd"), sym("p"), [sym("-"), sym("slen"), sym("off")], 16448, 0, 0]
                            ]
                        ],
                        [sym("if"), [sym("=="), sym("rc"), -4], [sym("continue")]],
                        [
                            sym("if"),
                            [sym("=="), sym("rc"), -11],
                            [
                                sym("let"),
                                [[sym("wdl"), sym("i64"), -1]],
                                [sym("if"), [sym("=="), sym("tmo_ms"), 0], [sym("ret"), -1]],
                                [
                                    sym("if"),
                                    [sym(">"), sym("tmo_ms"), 0],
                                    [
                                        sym("let-mv"),
                                        [[sym("d2"), sym("i64")], [sym("w2"), sym("i64")]],
                                        [sym("call"), "rt_acr_net_wait_dl", sym("deadline"), sym("tmo_ms")],
                                        [sym("set!"), sym("deadline"), sym("d2")],
                                        [sym("set!"), sym("wdl"), sym("w2")]
                                    ]
                                ],
                                [sym("if"), [sym("and"), [sym(">"), sym("tmo_ms"), 0], [sym("<"), sym("wdl"), 0]], [sym("ret"), -1]],
                                [
                                    sym("if"),
                                    [
                                        sym("<="),
                                        [sym("call"), "rt_acr_reactor_wait_fd_dl", sym("fd"), 4, sym("wdl"), [sym("+"), sym("th"), 1]],
                                        0
                                    ],
                                    [sym("ret"), -1]
                                ],
                                [sym("continue")]
                            ]
                        ],
                        [sym("if"), [sym("<="), sym("rc"), 0], [sym("ret"), -1]],
                        [sym("set!"), sym("off"), [sym("+"), sym("off"), sym("rc")]]
                    ]
                ],
                [sym("ret"), sym("off")]
            ]
        ],
        [
            sym("routine"),
            "rt_acr_upb_write",
            [
                [sym("th"), sym("i64")],
                [sym("fd"), sym("i64")],
                [sym("data"), sym("val")],
                [sym("tmo_ms"), sym("i64")]
            ],
            sym("->"),
            [sym("val")],
            [
                sym("if"),
                [
                    sym("=="),
                    [sym("load-acq"), sym("i64"), [sym("i64->ptr"), [sym("sym-addr"), "acr_uring_pbuf_on"]], 0],
                    0
                ],
                [sym("ret"), [sym("fix-word"), -8]]
            ],
            [
                sym("let*"),
                [
                    [
                        sym("slen"),
                        sym("i64"),
                        [sym("load"), sym("i64"), [sym("i64->ptr"), [sym("-"), [sym("val->i64"), sym("data")], 2]], 8]
                    ],
                    [sym("big"), sym("i64"), [sym("if"), [sym(">"), sym("slen"), 4096], 1, 0]],
                    [sym("sbuf"), sym("i64"), [sym("ptr->i64"), [sym("alloca"), 4096]]]
                ],
                [
                    sym("if"),
                    [
                        sym("or"),
                        [sym("=="), sym("tmo_ms"), 0],
                        [sym("=="), sym("slen"), 0],
                        [sym(">"), sym("slen"), 1048576],
                        [sym("=="), [sym("call"), "rt_acr_upb_stream_p", sym("th")], 0]
                    ],
                    [sym("ret"), [sym("fix-word"), -8]]
                ],
                [
                    sym("let"),
                    [
                        [
                            sym("stg"),
                            sym("i64"),
                            [
                                sym("if"),
                                [sym("!="), sym("big"), 0],
                                [sym("sys"), sym("mmap"), 0, 65536, 3, 34, -1, 0],
                                sym("sbuf")
                            ]
                        ]
                    ],
                    [
                        sym("if"),
                        [sym("or"), [sym("<="), sym("stg"), 0], [sym("u>"), sym("stg"), -4096]],
                        [sym("ret"), [sym("fix-word"), -8]]
                    ],
                    [
                        sym("let"),
                        [[sym("sbl"), sym("i64"), [sym("call"), "rt_acr_upb_begin", sym("fd")]]],
                        [
                            sym("if"),
                            [sym("=="), [sym("and"), sym("sbl"), 1], 0],
                            [
                                sym("progn"),
                                [sym("if"), [sym("!="), sym("sbl"), 0], [sym("call-void"), "rt_spin_unlock", sym("sbl")]],
                                [sym("if"), [sym("!="), sym("big"), 0], [sym("sys-void"), sym("munmap"), sym("stg"), 65536]],
                                [sym("ret"), [sym("fix-word"), -8]]
                            ]
                        ],
                        [
                            sym("let-mv"),
                            [[sym("off"), sym("i64")], [sym("status"), sym("i64")]],
                            [
                                sym("call"),
                                "rt_acr_upb_send_loop",
                                [sym("and"), sym("sbl"), -2],
                                sym("th"),
                                sym("fd"),
                                sym("data"),
                                sym("tmo_ms"),
                                sym("stg")
                            ],
                            [sym("if"), [sym("!="), sym("big"), 0], [sym("sys-void"), sym("munmap"), sym("stg"), 65536]],
                            [
                                sym("let"),
                                [
                                    [
                                        sym("total"),
                                        sym("i64"),
                                        [
                                            sym("if"),
                                            [sym("=="), sym("status"), 0],
                                            sym("off"),
                                            [
                                                sym("if"),
                                                [sym("=="), sym("status"), 2],
                                                [sym("call"), "rt_acr_upb_send_sync", sym("th"), sym("fd"), sym("data"), sym("off"), sym("tmo_ms")],
                                                -1
                                            ]
                                        ]
                                    ]
                                ],
                                [sym("call-void"), "rt_acr_tcp_fd_put", sym("th")],
                                [
                                    sym("ret"),
                                    [sym("if"), [sym(">="), sym("total"), 0], [sym("fix-word"), [sym("shl"), sym("total"), 3]], [None]]
                                ]
                            ]
                        ]
                    ]
                ]
            ]
        ]
    ]

# Return every completion I/O Alien-S v2 form, appended to the reactor's form list.
def xa_acr_upb_routines():
    return xa_append_fast(
        xa_acr_upb_data_forms(),
        xa_append_fast(
            xa_acr_upb_ring_routines(),
            xa_append_fast(
                xa_acr_upb_stash_routines(),
                xa_append_fast(
                    xa_acr_upb_cqe_routines(),
                    xa_append_fast(
                        xa_acr_upb_cancel_routines(),
                        xa_append_fast(
                            xa_acr_upb_op_routines(),
                            xa_append_fast(xa_acr_upb_read_routines(), xa_acr_upb_send_routines())
                        )
                    )
                )
            )
        )
    )

# Return the exact signature allowlist for every routine in xa-acr-upb-routines.
def xa_acr_upb_expected_sigs():
    return [
        ["rt_acr_upb_choose", None, ["i64"]],
        ["rt_acr_upb_setup", ["i64"], ["i64"]],
        ["rt_acr_upb_free", ["i64"], None],
        ["rt_acr_upb_recycle_locked", ["i64", "i64"], None],
        ["rt_acr_upb_ent", ["i64", "i64"], ["i64"]],
        ["rt_acr_upb_pinned", ["i64", "i64"], ["i64"]],
        ["rt_acr_upb_sqe_locked", ["i64", "i64", "i64"], ["i64"]],
        ["rt_acr_upb_put_sqe", ["i64", "i64", "i64"], ["i64"]],
        ["rt_acr_upb_push_locked", ["i64", "i64", "i64", "i64"], None],
        ["rt_acr_upb_take_locked", ["i64", "i64", "i64", "i64"], ["i64"]],
        ["rt_acr_upb_forget_locked", ["i64", "i64", "i64"], ["i64"]],
        ["rt_acr_upb_ms_cqe_locked", ["i64", "i64", "i64", "i64", "i64", "i64"], ["i64"]],
        ["rt_acr_upb_deliver_locked", ["i64", "i64", "i64", "i64"], ["i64"]],
        ["rt_acr_upb_find_locked", ["i64", "i64", "i64", "i64"], ["i64"]],
        ["rt_acr_upb_cqe_locked", ["i64", "i64", "i64", "i64", "i64", "i64"], ["i64"]],
        ["rt_acr_upb_cancel_locked", ["i64", "i64", "i64"], None],
        ["rt_acr_upb_retire_locked", ["i64", "i64", "i64"], ["i64"]],
        ["rt_acr_upb_test_stat", ["i64"], ["i64"]],
        ["rt_acr_upb_begin", ["i64"], ["i64"]],
        ["rt_acr_upb_park", ["i64", "i64"], ["i64"]],
        ["rt_acr_upb_token_locked", ["i64", "i64", "i64"], ["i64"]],
        ["rt_acr_upb_stream_p", ["i64"], ["i64"]],
        ["rt_acr_upb_fill", ["i64", "i64", "i64", "i64", "i64", "i64"], None],
        ["rt_acr_upb_recv_locked", ["i64", "i64", "i64", "i64"], ["i64"]],
        ["rt_acr_upb_read", ["i64", "i64", "i64", "i64"], ["val"]],
        ["rt_acr_upb_send_loop", ["i64", "i64", "i64", "val", "i64", "i64"], ["i64", "i64"]],
        ["rt_acr_upb_send_sync", ["i64", "i64", "val", "i64", "i64"], ["i64"]],
        ["rt_acr_upb_write", ["i64", "i64", "val", "i64"], ["val"]]
    ]

# Return the trailing uring-only .data IR: the issuer-rejection counter and the requested
# buffer count. Emitters place it after all other data so no epoll offset moves.
def xa_acr_upb_uring_data_ir():
    return reverse(xa_asm(None, label("acr_uring_eexist"), quad_data(0), label("acr_uring_pbuf_on"), quad_data(0)))


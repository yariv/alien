// [Alien pure view (ts) | 11 fns, 0 structs | 0 effectful]
// integer model: every Alien integer is a BigInt (123n; exact, arbitrary precision); f64 values are Numbers;
// mixing the two throws TypeError as in Alien. String(x) prints an integer without the n suffix.
// Alien semantics helpers used below
const sym = (s: string): symbol => Symbol.for(s); // an Alien symbol: interned by name, so === / switch compare symbols by name

/** Return the environment key read once when the DEFER ring mode is chosen. */
// local
function xaAcrUpbDataForms(): unknown {
  return [[sym("data"), "acr_d_env_uring_pbuf", "raw", "ALIEN_ACR_URING_PBUF="]];
}

/**
 * Return the provided-buffer-ring lifecycle routines: mode choice, setup, teardown and
 * buffer return. Setup runs on the enabled ring owner under the shard lock.
 */
// local
function xaAcrUpbRingRoutines(): unknown {
  return [
    [
      sym("routine"),
      "rt_acr_upb_choose",
      null,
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
              21n,
              1n,
              0n,
              256n
            ]
          ],
          [sym("n"), sym("i64"), 2n]
        ],
        [sym("if"), [sym("=="), sym("v"), 1n], [sym("set!"), sym("v"), 256n]],
        [
          sym("while"),
          [sym("<="), [sym("shl"), sym("n"), 1n], sym("v")],
          [sym("set!"), sym("n"), [sym("shl"), sym("n"), 1n]]
        ],
        [
          sym("store-rel"),
          sym("i64"),
          [sym("i64->ptr"), [sym("sym-addr"), "acr_uring_pbuf_on"]],
          0n,
          [sym("if"), [sym("<"), sym("v"), 2n], 0n, sym("n")]
        ],
        [sym("ret"), 12801n]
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
            [sym("load-acq"), sym("i64"), [sym("i64->ptr"), [sym("sym-addr"), "acr_uring_pbuf_on"]], 0n]
          ],
          [
            sym("st"),
            sym("i64"),
            [sym("if"), [sym("<"), sym("n"), 2n], 0n, [sym("sys"), sym("mmap"), 0n, 2105344n, 3n, 34n, -1n, 0n]]
          ]
        ],
        [
          sym("if"),
          [sym("or"), [sym("<="), sym("st"), 0n], [sym("u>"), sym("st"), -4096n]],
          [sym("ret"), 0n]
        ],
        [
          sym("let"),
          [
            [
              sym("base"),
              sym("i64"),
              [sym("sys"), sym("mmap"), 0n, [sym("shl"), sym("n"), 12n], 3n, 34n, -1n, 0n]
            ],
            [sym("reg"), sym("i64"), [sym("ptr->i64"), [sym("alloca"), 40n]]],
            [sym("i"), sym("i64"), 0n]
          ],
          [
            sym("if"),
            [sym("or"), [sym("<="), sym("base"), 0n], [sym("u>"), sym("base"), -4096n]],
            [sym("progn"), [sym("sys-void"), sym("munmap"), sym("st"), 2105344n], [sym("ret"), 0n]]
          ],
          [
            sym("while"),
            [sym("<"), sym("i"), sym("n")],
            [
              sym("let"),
              [[sym("e"), sym("i64"), [sym("+"), sym("st"), [sym("shl"), sym("i"), 4n]]]],
              [
                sym("store"),
                sym("i64"),
                [sym("i64->ptr"), sym("e")],
                0n,
                [sym("+"), sym("base"), [sym("shl"), sym("i"), 12n]]
              ],
              [sym("store"), sym("i32"), [sym("i64->ptr"), sym("e")], 8n, [sym("trunc"), sym("i32"), 4096n]],
              [sym("store"), sym("i16"), [sym("i64->ptr"), sym("e")], 12n, [sym("trunc"), sym("i16"), sym("i")]]
            ],
            [sym("set!"), sym("i"), [sym("+"), sym("i"), 1n]]
          ],
          [
            sym("store-rel"),
            sym("i16"),
            [sym("i64->ptr"), sym("st")],
            14n,
            [sym("trunc"), sym("i16"), sym("n")]
          ],
          [sym("memset"), [sym("i64->ptr"), sym("reg")], 0n, 40n],
          [sym("store"), sym("i64"), [sym("i64->ptr"), sym("reg")], 0n, sym("st")],
          [sym("store"), sym("i32"), [sym("i64->ptr"), sym("reg")], 8n, [sym("trunc"), sym("i32"), sym("n")]],
          [sym("store"), sym("i16"), [sym("i64->ptr"), sym("reg")], 12n, [sym("trunc"), sym("i16"), 1n]],
          [
            sym("if"),
            [
              sym("<"),
              [
                sym("call"),
                "rt_acr_sys_io_uring_register",
                [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 0n],
                22n,
                sym("reg"),
                1n
              ],
              0n
            ],
            [
              sym("progn"),
              [sym("sys-void"), sym("munmap"), sym("base"), [sym("shl"), sym("n"), 12n]],
              [sym("sys-void"), sym("munmap"), sym("st"), 2105344n],
              [sym("ret"), 0n]
            ]
          ],
          [sym("store"), sym("i64"), [sym("i64->ptr"), sym("r")], 296n, sym("base")],
          [sym("store"), sym("i64"), [sym("i64->ptr"), sym("r")], 304n, sym("n")],
          [sym("store"), sym("i64"), [sym("i64->ptr"), sym("r")], 312n, 0n],
          [sym("store"), sym("i64"), [sym("i64->ptr"), sym("r")], 288n, sym("st")],
          [sym("ret"), sym("n")]
        ]
      ]
    ],
    [
      sym("routine"),
      "rt_acr_upb_free",
      [[sym("r"), sym("i64")]],
      sym("->"),
      null,
      [sym("attrs"), sym("noguard")],
      [
        sym("let"),
        [[sym("st"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 288n]]],
        [sym("if"), [sym("=="), sym("st"), 0n], [sym("ret")]],
        [
          sym("let"),
          [[sym("reg"), sym("i64"), [sym("ptr->i64"), [sym("alloca"), 40n]]]],
          [sym("memset"), [sym("i64->ptr"), sym("reg")], 0n, 40n],
          [sym("store"), sym("i16"), [sym("i64->ptr"), sym("reg")], 12n, [sym("trunc"), sym("i16"), 1n]],
          [
            sym("call"),
            "rt_acr_sys_io_uring_register",
            [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 0n],
            23n,
            sym("reg"),
            1n
          ]
        ],
        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("r")], 288n, 0n],
        [
          sym("sys-void"),
          sym("munmap"),
          [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 296n],
          [sym("shl"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 376n], 12n]
        ],
        [sym("sys-void"), sym("munmap"), sym("st"), 2105344n]
      ]
    ],
    [
      sym("routine"),
      "rt_acr_upb_recycle_locked",
      [[sym("r"), sym("i64")], [sym("bid"), sym("i64")]],
      sym("->"),
      null,
      [sym("attrs"), sym("noguard")],
      [
        sym("let*"),
        [
          [sym("ring"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 288n]],
          [sym("tail"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 304n]],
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
                  [sym("-"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 376n], 1n]
                ],
                4n
              ]
            ]
          ]
        ],
        [
          sym("store"),
          sym("i64"),
          [sym("i64->ptr"), sym("e")],
          0n,
          [
            sym("+"),
            [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 296n],
            [sym("shl"), sym("bid"), 12n]
          ]
        ],
        [sym("store"), sym("i32"), [sym("i64->ptr"), sym("e")], 8n, [sym("trunc"), sym("i32"), 4096n]],
        [sym("store"), sym("i16"), [sym("i64->ptr"), sym("e")], 12n, [sym("trunc"), sym("i16"), sym("bid")]],
        [sym("set!"), sym("tail"), [sym("and"), [sym("+"), sym("tail"), 1n], 65535n]],
        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("r")], 304n, sym("tail")],
        [
          sym("store-rel"),
          sym("i16"),
          [sym("i64->ptr"), sym("ring")],
          14n,
          [sym("trunc"), sym("i16"), sym("tail")]
        ],
        [
          sym("store"),
          sym("i64"),
          [sym("i64->ptr"), sym("r")],
          344n,
          [sym("+"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 344n], 1n]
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
          [sym("+"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 288n], 8192n],
          [sym("shl"), sym("fd"), 5n]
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
          [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("sb")], 64n], 0n],
          [sym("u>="), sym("fd"), 65536n]
        ],
        [sym("ret"), 0n]
      ],
      [
        sym("let"),
        [[sym("r"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("sb")], 48n]]],
        [
          sym("if"),
          [
            sym("or"),
            [sym("=="), sym("r"), 0n],
            [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 288n], 0n]
          ],
          [sym("ret"), 0n]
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
                    [sym("load"), sym("i64"), [sym("i64->ptr"), sym("e")], 0n],
                    [sym("load"), sym("i64"), [sym("i64->ptr"), sym("e")], 8n]
                  ],
                  [sym("load"), sym("i64"), [sym("i64->ptr"), sym("e")], 24n]
                ],
                0n
              ],
              0n,
              1n
            ]
          ]
        ]
      ]
    ]
  ];
}

/**
 * Return the SQE and stash routines: SQE construction for both op kinds, ordered stash
 * append/drain, and the forget hook that discards a closing fd's state.
 */
// local
function xaAcrUpbStashRoutines(): unknown {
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
        [sym("!="), [sym("load-acq"), sym("i64"), [sym("i64->ptr"), sym("r")], 216n], 0n],
        [sym("ret"), 0n]
      ],
      [
        sym("if"),
        [sym("!="), [sym("and"), sym("id"), 2305843009213693952n], 0n],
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
                  [sym("call"), "rt_acr_upb_ent", sym("r"), [sym("-"), [sym("and"), sym("id"), 131071n], 1n]]
                ],
                0n
              ],
              sym("id")
            ],
            [sym("ret"), 1n]
          ],
          [
            sym("store"),
            sym("i64"),
            [sym("i64->ptr"), sym("r")],
            192n,
            [sym("+"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 192n], 1n]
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
            [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 88n]
          ],
          [sym("=="), [sym("call"), "rt_acr_uring_flush_locked", sym("r")], 0n]
        ],
        [sym("ret"), 0n]
      ],
      [
        sym("let*"),
        [
          [
            sym("ms"),
            sym("i64"),
            [sym("if"), [sym("!="), [sym("and"), sym("id"), 2305843009213693952n], 0n], 1n, 0n]
          ],
          [
            sym("st"),
            sym("ptr"),
            [sym("i64->ptr"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 64n]]
          ],
          [sym("tail"), sym("i64"), [sym("zext"), sym("i64"), [sym("load"), sym("i32"), sym("st"), 0n]]],
          [
            sym("slot"),
            sym("i64"),
            [sym("and"), sym("tail"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 80n]]
          ],
          [
            sym("p"),
            sym("ptr"),
            [
              sym("i64->ptr"),
              [
                sym("+"),
                [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 24n],
                [sym("shl"), sym("slot"), 6n]
              ]
            ]
          ]
        ],
        [
          sym("store"),
          sym("i64"),
          sym("p"),
          0n,
          [
            sym("or"),
            [sym("if"), [sym("!="), sym("ms"), 0n], 204827n, 26n],
            [sym("shl"), [sym("-"), [sym("and"), sym("id"), 131071n], 1n], 32n]
          ]
        ],
        [sym("store"), sym("i64"), sym("p"), 8n, 0n],
        [
          sym("store"),
          sym("i64"),
          sym("p"),
          16n,
          [
            sym("if"),
            [sym("!="), sym("ms"), 0n],
            0n,
            [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 184n]
          ]
        ],
        [
          sym("store"),
          sym("i64"),
          sym("p"),
          24n,
          [
            sym("if"),
            [sym("!="), sym("ms"), 0n],
            0n,
            [sym("or"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 192n], [sym("shl"), 16384n, 32n]]
          ]
        ],
        [sym("store"), sym("i64"), sym("p"), 32n, sym("id")],
        [sym("store"), sym("i64"), sym("p"), 40n, sym("ms")],
        [sym("store"), sym("i64"), sym("p"), 48n, 0n],
        [sym("store"), sym("i64"), sym("p"), 56n, 0n],
        [
          sym("store"),
          sym("i32"),
          [
            sym("i64->ptr"),
            [
              sym("+"),
              [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 72n],
              [sym("shl"), sym("slot"), 2n]
            ]
          ],
          0n,
          [sym("trunc"), sym("i32"), sym("slot")]
        ],
        [
          sym("store-rel"),
          sym("i32"),
          sym("st"),
          0n,
          [sym("trunc"), sym("i32"), [sym("+"), sym("tail"), 1n]]
        ],
        [
          sym("let"),
          [[sym("off"), sym("i64"), [sym("if"), [sym("!="), sym("ms"), 0n], 320n, 328n]]],
          [
            sym("store"),
            sym("i64"),
            [sym("i64->ptr"), sym("r")],
            sym("off"),
            [sym("+"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], sym("off")], 1n]
          ]
        ],
        [sym("ret"), 1n]
      ]
    ],
    [
      sym("routine"),
      "rt_acr_upb_push_locked",
      [[sym("r"), sym("i64")], [sym("e"), sym("i64")], [sym("bid"), sym("i64")], [sym("n"), sym("i64")]],
      sym("->"),
      null,
      [sym("attrs"), sym("noguard")],
      [
        sym("let*"),
        [
          [
            sym("meta"),
            sym("i64"),
            [sym("+"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 288n], 4096n]
          ],
          [sym("m"), sym("i64"), [sym("+"), sym("meta"), [sym("shl"), sym("bid"), 3n]]],
          [
            sym("tail"),
            sym("i64"),
            [sym("zext"), sym("i64"), [sym("load"), sym("i32"), [sym("i64->ptr"), sym("e")], 12n]]
          ]
        ],
        [sym("store"), sym("i32"), [sym("i64->ptr"), sym("m")], 0n, [sym("trunc"), sym("i32"), 0n]],
        [sym("store"), sym("i32"), [sym("i64->ptr"), sym("m")], 4n, [sym("trunc"), sym("i32"), sym("n")]],
        [
          sym("if"),
          [sym("!="), sym("tail"), 0n],
          [
            sym("store"),
            sym("i32"),
            [sym("i64->ptr"), [sym("+"), sym("meta"), [sym("shl"), [sym("-"), sym("tail"), 1n], 3n]]],
            0n,
            [sym("trunc"), sym("i32"), [sym("+"), sym("bid"), 1n]]
          ],
          [
            sym("store"),
            sym("i32"),
            [sym("i64->ptr"), sym("e")],
            8n,
            [sym("trunc"), sym("i32"), [sym("+"), sym("bid"), 1n]]
          ]
        ],
        [
          sym("store"),
          sym("i32"),
          [sym("i64->ptr"), sym("e")],
          12n,
          [sym("trunc"), sym("i32"), [sym("+"), sym("bid"), 1n]]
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
          [sym("got"), sym("i64"), 0n],
          [
            sym("meta"),
            sym("i64"),
            [sym("+"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 288n], 4096n]
          ],
          [sym("base"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 296n]]
        ],
        [
          sym("while"),
          [
            sym("and"),
            [sym("<"), sym("got"), sym("max")],
            [
              sym("!="),
              [sym("load"), sym("i32"), [sym("i64->ptr"), sym("e")], 8n],
              [sym("trunc"), sym("i32"), 0n]
            ]
          ],
          [
            sym("let*"),
            [
              [
                sym("bid"),
                sym("i64"),
                [
                  sym("-"),
                  [sym("zext"), sym("i64"), [sym("load"), sym("i32"), [sym("i64->ptr"), sym("e")], 8n]],
                  1n
                ]
              ],
              [sym("m"), sym("i64"), [sym("+"), sym("meta"), [sym("shl"), sym("bid"), 3n]]],
              [sym("off"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("e")], 16n]],
              [
                sym("left"),
                sym("i64"),
                [
                  sym("-"),
                  [sym("zext"), sym("i64"), [sym("load"), sym("i32"), [sym("i64->ptr"), sym("m")], 4n]],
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
              [sym(">"), sym("k"), 0n],
              [
                sym("memcpy"),
                [sym("i64->ptr"), [sym("+"), sym("dst"), sym("got")]],
                [sym("i64->ptr"), [sym("+"), [sym("+"), sym("base"), [sym("shl"), sym("bid"), 12n]], sym("off")]],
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
                  8n,
                  [sym("load"), sym("i32"), [sym("i64->ptr"), sym("m")], 0n]
                ],
                [
                  sym("if"),
                  [
                    sym("=="),
                    [sym("load"), sym("i32"), [sym("i64->ptr"), sym("e")], 8n],
                    [sym("trunc"), sym("i32"), 0n]
                  ],
                  [sym("store"), sym("i32"), [sym("i64->ptr"), sym("e")], 12n, [sym("trunc"), sym("i32"), 0n]]
                ],
                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("e")], 16n, 0n],
                [sym("call-void"), "rt_acr_upb_recycle_locked", sym("r"), sym("bid")]
              ],
              [sym("store"), sym("i64"), [sym("i64->ptr"), sym("e")], 16n, [sym("+"), sym("off"), sym("k")]]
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
          [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 288n], 0n],
          [sym("u>="), sym("fd"), 65536n]
        ],
        [sym("ret"), 0n]
      ],
      [
        sym("let*"),
        [
          [sym("e"), sym("i64"), [sym("call"), "rt_acr_upb_ent", sym("r"), sym("fd")]],
          [sym("id"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("e")], 0n]],
          [
            sym("meta"),
            sym("i64"),
            [sym("+"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 288n], 4096n]
          ]
        ],
        [
          sym("while"),
          [
            sym("!="),
            [sym("load"), sym("i32"), [sym("i64->ptr"), sym("e")], 8n],
            [sym("trunc"), sym("i32"), 0n]
          ],
          [
            sym("let"),
            [
              [
                sym("bid"),
                sym("i64"),
                [
                  sym("-"),
                  [sym("zext"), sym("i64"), [sym("load"), sym("i32"), [sym("i64->ptr"), sym("e")], 8n]],
                  1n
                ]
              ]
            ],
            [
              sym("store"),
              sym("i32"),
              [sym("i64->ptr"), sym("e")],
              8n,
              [
                sym("load"),
                sym("i32"),
                [sym("i64->ptr"), [sym("+"), sym("meta"), [sym("shl"), sym("bid"), 3n]]],
                0n
              ]
            ],
            [sym("call-void"), "rt_acr_upb_recycle_locked", sym("r"), sym("bid")]
          ]
        ],
        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("e")], 0n, 0n],
        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("e")], 8n, 0n],
        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("e")], 16n, 0n],
        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("e")], 24n, 0n],
        [
          sym("if"),
          [sym("!="), sym("id"), 0n],
          [
            sym("progn"),
            [
              sym("store"),
              sym("i64"),
              [sym("i64->ptr"), sym("r")],
              208n,
              [sym("+"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 208n], 1n]
            ],
            [
              sym("store"),
              sym("i64"),
              [sym("i64->ptr"), sym("r")],
              360n,
              [sym("+"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 360n], 1n]
            ],
            [
              sym("if"),
              [sym("=="), [sym("call"), "rt_acr_uring_cancel_token_locked", sym("r"), sym("id")], 0n],
              [sym("ret"), 2n]
            ],
            [sym("if"), [sym("!="), [sym("call"), "rt_acr_uring_local_p", sym("sb")], 0n], [sym("ret"), 1n]],
            [
              sym("store"),
              sym("i64"),
              [sym("i64->ptr"), sym("r")],
              248n,
              [sym("+"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 248n], 1n]
            ],
            [sym("call-void"), "rt_acr_uring_kick", sym("sb")]
          ]
        ],
        [sym("ret"), 0n]
      ]
    ]
  ];
}

/**
 * Return the completion-side routines: multishot RECV and SEND CQE delivery, SEND
 * cancellation and ring teardown. Each keeps kernel-visible memory reserved until it is safe.
 */
// local
function xaAcrUpbCqeRoutines(): unknown {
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
          [sym("fd"), sym("i64"), [sym("-"), [sym("and"), sym("id"), 131071n], 1n]],
          [sym("e"), sym("i64"), [sym("call"), "rt_acr_upb_ent", sym("r"), sym("fd")]],
          [sym("bid"), sym("i64"), [sym("and"), [sym("shr"), sym("flags"), 16n], 65535n]],
          [
            sym("buf"),
            sym("i64"),
            [
              sym("if"),
              [
                sym("and"),
                [sym("!="), [sym("and"), sym("flags"), 1n], 0n],
                [sym("!="), sym("res"), -105n],
                [sym("u<"), sym("bid"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 376n]]
              ],
              1n,
              0n
            ]
          ]
        ],
        [
          sym("if"),
          [sym("!="), sym("buf"), 0n],
          [
            sym("store"),
            sym("i64"),
            [sym("i64->ptr"), sym("r")],
            336n,
            [sym("+"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 336n], 1n]
          ]
        ],
        [
          sym("if"),
          [sym("!="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("e")], 0n], sym("id")],
          [
            sym("progn"),
            [
              sym("if"),
              [sym("!="), sym("buf"), 0n],
              [sym("call-void"), "rt_acr_upb_recycle_locked", sym("r"), sym("bid")]
            ],
            [sym("ret"), sym("wake0")]
          ]
        ],
        [
          sym("if"),
          [sym("!="), sym("buf"), 0n],
          [
            sym("if"),
            [sym(">"), sym("res"), 0n],
            [sym("call-void"), "rt_acr_upb_push_locked", sym("r"), sym("e"), sym("bid"), sym("res")],
            [sym("call-void"), "rt_acr_upb_recycle_locked", sym("r"), sym("bid")]
          ]
        ],
        [
          sym("if"),
          [sym("=="), [sym("and"), sym("flags"), 2n], 0n],
          [
            sym("progn"),
            [sym("store"), sym("i64"), [sym("i64->ptr"), sym("e")], 0n, 0n],
            [
              sym("if"),
              [sym("=="), sym("res"), -105n],
              [
                sym("store"),
                sym("i64"),
                [sym("i64->ptr"), sym("r")],
                352n,
                [sym("+"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 352n], 1n]
              ]
            ],
            [
              sym("if"),
              [
                sym("or"),
                [sym("=="), sym("res"), 0n],
                [
                  sym("and"),
                  [sym("<"), sym("res"), 0n],
                  [sym("!="), sym("res"), -105n],
                  [sym("!="), sym("res"), -125n]
                ]
              ],
              [
                sym("store"),
                sym("i64"),
                [sym("i64->ptr"), sym("e")],
                24n,
                [sym("if"), [sym("=="), sym("res"), 0n], 1n, sym("res")]
              ]
            ]
          ]
        ],
        [
          sym("if"),
          [sym(">"), sym("res"), 0n],
          [sym("store"), sym("i64"), [sym("i64->ptr"), sym("r")], 272n, 1n]
        ],
        [
          sym("if"),
          [sym("!="), [sym("and"), sym("flags"), 2n], 0n],
          [
            sym("store"),
            sym("i64"),
            [sym("i64->ptr"), sym("r")],
            200n,
            [sym("+"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 200n], 1n]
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
          [sym("call"), "rt_acr_reactor_fd_iter", [sym("+"), sym("sb"), 24n], sym("fd")],
          [
            sym("let"),
            [[sym("w"), sym("i64"), sym("c0")]],
            [
              sym("while"),
              [sym("!="), sym("w"), 0n],
              [
                sym("let"),
                [
                  [
                    sym("n"),
                    sym("i64"),
                    [sym("load"), sym("i64"), [sym("i64->ptr"), [sym("+"), sym("w"), sym("noff")]], 0n]
                  ]
                ],
                [
                  sym("if"),
                  [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 112n], 4n],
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
                          [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 184n],
                          [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 192n]
                        ]
                      ]
                    ],
                    [
                      sym("if"),
                      [sym("=="), sym("rc"), 0n],
                      [
                        sym("let"),
                        [[sym("end"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("e")], 24n]]],
                        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("e")], 24n, 0n],
                        [
                          sym("set!"),
                          sym("rc"),
                          [
                            sym("if"),
                            [sym("=="), sym("end"), 1n],
                            -2000n,
                            [
                              sym("if"),
                              [sym("!="), sym("end"), 0n],
                              sym("end"),
                              [sym("if"), [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("e")], 0n], 0n], -105n, 0n]
                            ]
                          ]
                        ]
                      ]
                    ],
                    [sym("if"), [sym("=="), sym("rc"), 0n], [sym("ret"), sym("wake")]],
                    [sym("call-void"), "rt_acr_reactor_unlink_locked", [sym("+"), sym("sb"), 24n], sym("w")],
                    [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 48n, sym("rc")],
                    [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 0n, sym("wake")],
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
            [sym("!="), sym("w"), 0n],
            [
              sym("if"),
              [
                sym("and"),
                [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 104n], sym("id")],
                [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 112n], 3n]
              ],
              [sym("ret"), sym("w")]
            ],
            [
              sym("set!"),
              sym("w"),
              [sym("load"), sym("i64"), [sym("i64->ptr"), [sym("+"), sym("w"), sym("noff")]], 0n]
            ]
          ]
        ]
      ],
      [
        sym("let"),
        [[sym("slot"), sym("i64"), [sym("+"), sym("r"), 312n]]],
        [
          sym("while"),
          [sym("!="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("slot")], 0n], 0n],
          [
            sym("let"),
            [[sym("w"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("slot")], 0n]]],
            [
              sym("if"),
              [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 104n], sym("id")],
              [
                sym("progn"),
                [
                  sym("store"),
                  sym("i64"),
                  [sym("i64->ptr"), sym("slot")],
                  0n,
                  [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 0n]
                ],
                [sym("ret"), [sym("-"), 0n, sym("w")]]
              ]
            ],
            [sym("set!"), sym("slot"), sym("w")]
          ]
        ]
      ],
      [sym("ret"), 0n]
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
        [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 288n], 0n],
        [sym("ret"), sym("wake0")]
      ],
      [
        sym("if"),
        [sym("!="), [sym("and"), sym("id"), 2305843009213693952n], 0n],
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
        368n,
        [sym("-"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 368n], 1n]
      ],
      [
        sym("let*"),
        [
          [sym("whd"), sym("i64"), [sym("+"), sym("sb"), 24n]],
          [
            sym("w0"),
            sym("i64"),
            [
              sym("call"),
              "rt_acr_upb_find_locked",
              sym("whd"),
              sym("r"),
              [sym("-"), [sym("and"), sym("id"), 131071n], 1n],
              sym("id")
            ]
          ],
          [sym("w"), sym("i64"), [sym("if"), [sym("<"), sym("w0"), 0n], [sym("-"), 0n, sym("w0")], sym("w0")]]
        ],
        [sym("if"), [sym("=="), sym("w"), 0n], [sym("ret"), sym("wake0")]],
        [
          sym("if"),
          [sym(">"), sym("w0"), 0n],
          [sym("call-void"), "rt_acr_reactor_unlink_locked", sym("whd"), sym("w")]
        ],
        [
          sym("store"),
          sym("i64"),
          [sym("i64->ptr"), sym("w")],
          48n,
          [sym("if"), [sym("and"), [sym("<"), sym("w0"), 0n], [sym("<="), sym("res"), 0n]], -125n, sym("res")]
        ],
        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 176n, sym("flags")],
        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 0n, sym("wake0")],
        [sym("ret"), sym("w")]
      ]
    ]
  ];
}

/**
 * Return the cancellation and teardown routines: reserved-waiter cancellation (oneshot ADDs and SEND
 * ops), ring retirement, and the test counters. None releases memory the kernel may still touch.
 */
// local
function xaAcrUpbCancelRoutines(): unknown {
  return [
    [
      sym("routine"),
      "rt_acr_uring_cancel_locked",
      [[sym("sb"), sym("i64")], [sym("w"), sym("i64")], [sym("res"), sym("i64")]],
      sym("->"),
      null,
      [sym("attrs"), sym("noguard")],
      [
        sym("if"),
        [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 112n], 3n],
        [
          sym("progn"),
          [sym("call-void"), "rt_acr_upb_cancel_locked", sym("sb"), sym("w"), sym("res")],
          [sym("ret")]
        ]
      ],
      [
        sym("let"),
        [[sym("id"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 104n]]],
        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 48n, sym("res")],
        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 104n, [sym("xor"), sym("id"), -1n]],
        [
          sym("if"),
          [sym(">"), sym("id"), 0n],
          [
            sym("let"),
            [[sym("r"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("sb")], 40n]]],
            [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 72n, 7n],
            [
              sym("store"),
              sym("i64"),
              [sym("i64->ptr"), sym("w")],
              0n,
              [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 144n]
            ],
            [sym("store"), sym("i64"), [sym("i64->ptr"), sym("r")], 144n, sym("w")],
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
      null,
      [sym("attrs"), sym("noguard")],
      [
        sym("let"),
        [[sym("r"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("sb")], 48n]]],
        [sym("if"), [sym("=="), sym("r"), 0n], [sym("ret")]],
        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 160n, 1n],
        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 168n, sym("res")],
        [
          sym("store"),
          sym("i64"),
          [sym("i64->ptr"), sym("w")],
          0n,
          [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 312n]
        ],
        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("r")], 312n, sym("w")],
        [
          sym("store"),
          sym("i64"),
          [sym("i64->ptr"), sym("r")],
          360n,
          [sym("+"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 360n], 1n]
        ],
        [
          sym("call"),
          "rt_acr_uring_cancel_token_locked",
          sym("r"),
          [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 104n]
        ],
        [
          sym("if"),
          [sym("=="), [sym("call"), "rt_acr_uring_local_p", sym("sb")], 0n],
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
        [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 288n], 0n],
        [sym("ret"), sym("wake0")]
      ],
      [
        sym("let*"),
        [
          [sym("whd"), sym("i64"), [sym("+"), sym("sb"), 24n]],
          [
            sym("wake"),
            sym("i64"),
            [sym("call"), "rt_acr_uring_harvest_locked", sym("sb"), sym("r"), sym("wake0")]
          ],
          [sym("w"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("whd")], 0n]]
        ],
        [
          sym("while"),
          [sym("!="), sym("w"), 0n],
          [
            sym("let"),
            [[sym("n"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 0n]]],
            [
              sym("if"),
              [sym(">="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 112n], 3n],
              [
                sym("let"),
                [
                  [
                    sym("got"),
                    sym("i64"),
                    [
                      sym("if"),
                      [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 112n], 3n],
                      0n,
                      [
                        sym("call"),
                        "rt_acr_upb_take_locked",
                        sym("r"),
                        [
                          sym("call"),
                          "rt_acr_upb_ent",
                          sym("r"),
                          [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 16n]
                        ],
                        [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 184n],
                        [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 192n]
                      ]
                    ]
                  ]
                ],
                [sym("call-void"), "rt_acr_reactor_unlink_locked", sym("whd"), sym("w")],
                [
                  sym("store"),
                  sym("i64"),
                  [sym("i64->ptr"), sym("w")],
                  48n,
                  [sym("if"), [sym(">"), sym("got"), 0n], sym("got"), -1000n]
                ],
                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 0n, sym("wake")],
                [sym("set!"), sym("wake"), sym("w")]
              ]
            ],
            [sym("set!"), sym("w"), sym("n")]
          ]
        ],
        [sym("set!"), sym("w"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 312n]],
        [
          sym("while"),
          [sym("!="), sym("w"), 0n],
          [
            sym("let"),
            [[sym("n"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 0n]]],
            [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 48n, -125n],
            [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 0n, sym("wake")],
            [sym("set!"), sym("wake"), sym("w")],
            [sym("set!"), sym("w"), sym("n")]
          ]
        ],
        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("r")], 312n, 0n],
        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("r")], 368n, 0n],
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
      [
        sym("if"),
        [sym("<"), sym("which"), 16n],
        [sym("tailcall"), "rt_acr_uring_test_stat", sym("which")]
      ],
      [
        sym("if"),
        [sym("=="), sym("which"), 25n],
        [
          sym("ret"),
          [sym("load-acq"), sym("i64"), [sym("i64->ptr"), [sym("sym-addr"), "acr_uring_pbuf_on"]], 0n]
        ]
      ],
      [
        sym("if"),
        [
          sym("or"),
          [sym("u>"), sym("which"), 24n],
          [
            sym("=="),
            [sym("load-acq"), sym("i64"), [sym("i64->ptr"), [sym("sym-addr"), "acr_reactor_inited"]], 0n],
            0n
          ]
        ],
        [sym("ret"), 0n]
      ],
      [
        sym("let"),
        [
          [
            sym("ws"),
            sym("i64"),
            [sym("load-acq"), sym("i64"), [sym("i64->ptr"), [sym("sym-addr"), "acr_reactor_wshards"]], 0n]
          ],
          [
            sym("nw"),
            sym("i64"),
            [sym("load-acq"), sym("i64"), [sym("i64->ptr"), [sym("sym-addr"), "acr_reactor_nwshards"]], 0n]
          ],
          [sym("i"), sym("i64"), 0n],
          [sym("n"), sym("i64"), 0n]
        ],
        [
          sym("while"),
          [sym("and"), [sym("!="), sym("ws"), 0n], [sym("<"), sym("i"), sym("nw")]],
          [
            sym("let"),
            [[sym("sb"), sym("i64"), [sym("+"), sym("ws"), [sym("shl"), sym("i"), 7n]]]],
            [sym("call-void"), "rt_spin_lock", sym("sb")],
            [
              sym("let"),
              [[sym("r"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("sb")], 48n]]],
              [
                sym("if"),
                [
                  sym("and"),
                  [sym("!="), sym("r"), 0n],
                  [sym("!="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 288n], 0n]
                ],
                [
                  sym("set!"),
                  sym("n"),
                  [
                    sym("+"),
                    sym("n"),
                    [
                      sym("if"),
                      [sym("=="), sym("which"), 16n],
                      1n,
                      [
                        sym("load"),
                        sym("i64"),
                        [sym("i64->ptr"), sym("r")],
                        [sym("+"), 320n, [sym("shl"), [sym("-"), sym("which"), 17n], 3n]]
                      ]
                    ]
                  ]
                ]
              ]
            ],
            [sym("call-void"), "rt_spin_unlock", sym("sb")]
          ],
          [sym("set!"), sym("i"), [sym("+"), sym("i"), 1n]]
        ],
        [sym("ret"), sym("n")]
      ]
    ]
  ];
}

/**
 * Return the actor-side routines: routing, parking a reader or SEND waiter and the read
 * hook. Every exit before a kernel op exists leaves the socket untouched for epoll.
 */
// local
function xaAcrUpbOpRoutines(): unknown {
  return [
    [
      sym("routine"),
      "rt_acr_upb_begin",
      [[sym("fd"), sym("i64")]],
      sym("->"),
      [sym("i64")],
      [sym("attrs"), sym("noguard")],
      [sym("if"), [sym("u>="), sym("fd"), 65536n], [sym("ret"), 0n]],
      [sym("call-void"), "rt_acr_reactor_ensure"],
      [
        sym("let"),
        [[sym("sb"), sym("i64"), [sym("call"), "rt_acr_reactor_lock_route", sym("fd"), 1n]]],
        [
          sym("if"),
          [sym("=="), [sym("call"), "rt_acr_uring_local_p", sym("sb")], 0n],
          [
            sym("progn"),
            [
              sym("if"),
              [sym("!="), [sym("call"), "rt_acr_upb_pinned", sym("sb"), sym("fd")], 0n],
              [sym("ret"), sym("sb")]
            ],
            [sym("call-void"), "rt_spin_unlock", sym("sb")],
            [sym("ret"), 0n]
          ]
        ],
        [
          sym("let"),
          [[sym("r"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("sb")], 48n]]],
          [
            sym("if"),
            [
              sym("or"),
              [sym("=="), sym("r"), 0n],
              [sym("!="), [sym("load-acq"), sym("i64"), [sym("i64->ptr"), sym("r")], 216n], 0n],
              [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 232n], 0n],
              [sym("=="), [sym("and"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 240n], 8192n], 0n]
            ],
            [
              sym("progn"),
              [
                sym("if"),
                [
                  sym("and"),
                  [sym("!="), sym("r"), 0n],
                  [sym("!="), [sym("call"), "rt_acr_upb_pinned", sym("sb"), sym("fd")], 0n]
                ],
                [sym("ret"), sym("sb")]
              ],
              [sym("call-void"), "rt_spin_unlock", sym("sb")],
              [sym("ret"), 0n]
            ]
          ],
          [
            sym("if"),
            [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 376n], 0n],
            [
              sym("let"),
              [[sym("n"), sym("i64"), [sym("call"), "rt_acr_upb_setup", sym("r")]]],
              [
                sym("store"),
                sym("i64"),
                [sym("i64->ptr"), sym("r")],
                376n,
                [sym("if"), [sym("=="), sym("n"), 0n], -1n, sym("n")]
              ]
            ]
          ],
          [
            sym("if"),
            [sym("<="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 376n], 0n],
            [sym("progn"), [sym("call-void"), "rt_spin_unlock", sym("sb")], [sym("ret"), 0n]]
          ],
          [sym("ret"), [sym("or"), sym("sb"), 1n]]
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
          [sym("r"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("sb")], 48n]],
          [sym("act"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 40n]],
          [sym("dl"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 32n]],
          [
            sym("op"),
            sym("i64"),
            [sym("if"), [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 112n], 3n], 1n, 0n]
          ]
        ],
        [
          sym("if"),
          [sym("=="), [sym("load-acq"), sym("i64"), [sym("i64->ptr"), sym("act")], 192n], 2n],
          [sym("progn"), [sym("call-void"), "rt_spin_unlock", sym("sb")], [sym("ret"), -4n]]
        ],
        [
          sym("if"),
          [
            sym("=="),
            [
              sym("call"),
              "rt_acr_tcp_fd_live_p",
              [sym("-"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 64n], 1n]
            ],
            0n
          ],
          [sym("progn"), [sym("call-void"), "rt_spin_unlock", sym("sb")], [sym("ret"), -9n]]
        ],
        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 48n, 0n],
        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 56n, 0n],
        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 72n, 0n],
        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 80n, 0n],
        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 88n, 0n],
        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 104n, 0n],
        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 160n, 0n],
        [
          sym("if"),
          [sym("!="), sym("op"), 0n],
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
                  [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 16n],
                  0n
                ]
              ]
            ],
            [
              sym("if"),
              [sym("=="), sym("tok"), 0n],
              [sym("progn"), [sym("call-void"), "rt_spin_unlock", sym("sb")], [sym("ret"), -1000n]]
            ],
            [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 104n, sym("tok")]
          ]
        ],
        [sym("store-rel"), sym("i64"), [sym("i64->ptr"), sym("act")], 216n, 0n],
        [
          sym("if"),
          [
            sym("and"),
            [sym("!="), sym("dl"), 0n],
            [sym("<"), [sym("call"), "rt_acr_reactor_heap_push", sym("sb"), sym("w")], 0n]
          ],
          [sym("progn"), [sym("call-void"), "rt_spin_unlock", sym("sb")], [sym("ret"), -12n]]
        ],
        [
          sym("if"),
          [
            sym("and"),
            [sym("!="), sym("op"), 0n],
            [
              sym("=="),
              [
                sym("call"),
                "rt_acr_uring_enqueue_locked",
                sym("r"),
                [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 104n],
                sym("w")
              ],
              0n
            ]
          ],
          [
            sym("progn"),
            [sym("call-void"), "rt_acr_reactor_heap_remove", sym("sb"), sym("w")],
            [sym("call-void"), "rt_spin_unlock", sym("sb")],
            [sym("ret"), -1000n]
          ]
        ],
        [sym("call-void"), "rt_acr_reactor_link_locked", [sym("+"), sym("sb"), 24n], sym("w")],
        [
          sym("if"),
          [sym("!="), sym("op"), 0n],
          [
            sym("store"),
            sym("i64"),
            [sym("i64->ptr"), sym("r")],
            368n,
            [sym("+"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 368n], 1n]
          ]
        ],
        [
          sym("call-void"),
          "rt_acr_reactor_publish_wait",
          sym("sb"),
          [sym("load"), sym("i64"), [sym("i64->ptr"), sym("sb")], 64n],
          sym("dl"),
          2n
        ],
        [sym("call-void"), "rt_acr_park_wait_io", sym("act")],
        [
          sym("while"),
          [sym("=="), [sym("load-acq"), sym("i64"), [sym("i64->ptr"), sym("w")], 56n], 0n],
          [sym("call-void"), "rt_acr_park_wait_io", sym("act")]
        ],
        [sym("ret"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 48n]]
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
        [
          [
            sym("gen"),
            sym("i64"),
            [sym("+"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("r")], 128n], 1n]
          ]
        ],
        [
          sym("if"),
          [sym(">="), sym("gen"), 17592186044416n],
          [
            sym("progn"),
            [sym("store-rel"), sym("i64"), [sym("i64->ptr"), sym("r")], 216n, 1n],
            [sym("ret"), 0n]
          ]
        ],
        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("r")], 128n, sym("gen")],
        [
          sym("ret"),
          [
            sym("or"),
            [
              sym("or"),
              [sym("or"), 4611686018427387904n, [sym("if"), [sym("!="), sym("ms"), 0n], 2305843009213693952n, 0n]],
              [sym("shl"), sym("gen"), 17n]
            ],
            [sym("+"), sym("fd"), 1n]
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
            [sym("load-acq"), sym("i64"), [sym("i64->ptr"), [sym("sym-addr"), "acr_tcp_fd_tbl"]], 0n]
          ]
        ],
        [
          sym("ret"),
          [
            sym("if"),
            [
              sym("and"),
              [sym("!="), sym("tbl"), 0n],
              [
                sym("=="),
                [
                  sym("load"),
                  sym("i64"),
                  [sym("i64->ptr"), [sym("+"), sym("tbl"), [sym("shl"), [sym("and"), sym("th"), 4095n], 6n]]],
                  24n
                ],
                1n
              ]
            ],
            1n,
            0n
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
      null,
      [sym("attrs"), sym("noguard")],
      [
        sym("let"),
        [[sym("act"), sym("i64"), [sym("call"), "rt_acr_current_actor"]]],
        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 16n, sym("fd")],
        [
          sym("store"),
          sym("i64"),
          [sym("i64->ptr"), sym("w")],
          24n,
          [sym("if"), [sym("=="), sym("op"), 27n], 1n, 4n]
        ],
        [
          sym("store"),
          sym("i64"),
          [sym("i64->ptr"), sym("w")],
          32n,
          [sym("if"), [sym("!="), sym("rel"), 0n], 1n, sym("dl")]
        ],
        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 40n, sym("act")],
        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 64n, [sym("+"), sym("th"), 1n]],
        [
          sym("store"),
          sym("i64"),
          [sym("i64->ptr"), sym("w")],
          112n,
          [sym("if"), [sym("=="), sym("op"), 27n], 4n, 3n]
        ],
        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 144n, sym("rel")],
        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 152n, sym("op")],
        [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 176n, 0n]
      ]
    ]
  ];
}

/**
 * Return the read routines: stash drain or RECV arm and park under the home shard lock, and the
 * rt_acr_tcp_read hook that turns the result into an Alien string or hands over to epoll.
 */
// local
function xaAcrUpbReadRoutines(): unknown {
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
          [sym("r"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("sb")], 48n]],
          [sym("e"), sym("i64"), [sym("call"), "rt_acr_upb_ent", sym("r"), sym("fd")]],
          [
            sym("got"),
            sym("i64"),
            [
              sym("call"),
              "rt_acr_upb_take_locked",
              sym("r"),
              sym("e"),
              [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 184n],
              [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 192n]
            ]
          ]
        ],
        [
          sym("if"),
          [sym(">"), sym("got"), 0n],
          [sym("progn"), [sym("call-void"), "rt_spin_unlock", sym("sb")], [sym("ret"), sym("got")]]
        ],
        [
          sym("let"),
          [[sym("end"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("e")], 24n]]],
          [
            sym("if"),
            [sym("!="), sym("end"), 0n],
            [
              sym("progn"),
              [sym("store"), sym("i64"), [sym("i64->ptr"), sym("e")], 24n, 0n],
              [sym("call-void"), "rt_spin_unlock", sym("sb")],
              [sym("ret"), [sym("if"), [sym("=="), sym("end"), 1n], -2000n, sym("end")]]
            ]
          ]
        ],
        [
          sym("if"),
          [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 32n], -1n],
          [
            sym("progn"),
            [sym("call-void"), "rt_spin_unlock", sym("sb")],
            [
              sym("ret"),
              [
                sym("if"),
                [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("e")], 0n], 0n],
                -1000n,
                -11n
              ]
            ]
          ]
        ],
        [
          sym("if"),
          [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("e")], 0n], 0n],
          [
            sym("let"),
            [
              [
                sym("tok"),
                sym("i64"),
                [
                  sym("if"),
                  [sym("=="), sym("local"), 0n],
                  0n,
                  [sym("call"), "rt_acr_upb_token_locked", sym("r"), sym("fd"), 1n]
                ]
              ],
              [sym("sp"), sym("i64"), [sym("call"), "rt_acr_reactor_fdst_ptr", sym("fd")]]
            ],
            [
              sym("if"),
              [
                sym("or"),
                [sym("=="), sym("tok"), 0n],
                [sym("=="), [sym("call"), "rt_acr_uring_enqueue_locked", sym("r"), sym("tok"), 0n], 0n]
              ],
              [sym("progn"), [sym("call-void"), "rt_spin_unlock", sym("sb")], [sym("ret"), -1000n]]
            ],
            [sym("store"), sym("i64"), [sym("i64->ptr"), sym("e")], 0n, sym("tok")],
            [
              sym("if"),
              [
                sym("and"),
                [sym("!="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("sp")], 24n], 0n],
                [
                  sym("=="),
                  [
                    sym("load"),
                    sym("i64"),
                    [sym("i64->ptr"), [sym("call"), "rt_acr_reactor_fdwt_ptr", sym("fd")]],
                    0n
                  ],
                  0n
                ]
              ],
              [
                sym("let"),
                [
                  [sym("wid"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("sp")], 24n]],
                  [sym("armed"), sym("i64"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("sp")], 48n]]
                ],
                [sym("call-void"), "rt_acr_uring_unwatch_locked", sym("r"), sym("sp")],
                [
                  sym("if"),
                  [sym("!="), sym("armed"), 0n],
                  [sym("call"), "rt_acr_uring_cancel_token_locked", sym("r"), sym("wid")]
                ]
              ]
            ]
          ]
        ],
        [
          sym("if"),
          [sym("=="), sym("local"), 0n],
          [
            sym("progn"),
            [
              sym("call"),
              "rt_acr_uring_cancel_token_locked",
              sym("r"),
              [sym("load"), sym("i64"), [sym("i64->ptr"), sym("e")], 0n]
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
            [sym("load-acq"), sym("i64"), [sym("i64->ptr"), [sym("sym-addr"), "acr_uring_pbuf_on"]], 0n],
            0n
          ],
          [sym("=="), [sym("call"), "rt_acr_upb_stream_p", sym("th")], 0n]
        ],
        [sym("ret"), [sym("fix-word"), 0n]]
      ],
      [
        sym("let"),
        [[sym("sbl"), sym("i64"), [sym("call"), "rt_acr_upb_begin", sym("fd")]]],
        [sym("if"), [sym("=="), sym("sbl"), 0n], [sym("ret"), [sym("fix-word"), 0n]]],
        [
          sym("let*"),
          [
            [sym("w"), sym("i64"), [sym("ptr->i64"), [sym("alloca"), 208n]]],
            [sym("stg"), sym("i64"), [sym("ptr->i64"), [sym("alloca"), 4096n]]],
            [
              sym("tslot"),
              sym("i64"),
              [
                sym("+"),
                [sym("load-acq"), sym("i64"), [sym("i64->ptr"), [sym("sym-addr"), "acr_tcp_fd_tbl"]], 0n],
                [sym("shl"), [sym("and"), sym("th"), 4095n], 6n]
              ]
            ],
            [
              sym("rel"),
              sym("i64"),
              [
                sym("if"),
                [sym(">"), sym("tmo_ms"), 0n],
                [sym("*"), [sym("if"), [sym(">"), sym("tmo_ms"), 86400000n], 86400000n, sym("tmo_ms")], 1000000n],
                0n
              ]
            ]
          ],
          [sym("store"), sym("i64"), [sym("i64->ptr"), sym("tslot")], 16n, 0n],
          [sym("call-void"), "rt_acr_upb_fill", sym("w"), sym("fd"), sym("th"), 27n, sym("rel"), 0n],
          [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 184n, sym("stg")],
          [
            sym("store"),
            sym("i64"),
            [sym("i64->ptr"), sym("w")],
            192n,
            [sym("if"), [sym(">"), sym("max_b"), 4096n], 4096n, sym("max_b")]
          ],
          [
            sym("if"),
            [sym("=="), sym("tmo_ms"), 0n],
            [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 32n, -1n]
          ],
          [
            sym("if"),
            [sym("and"), [sym("=="), [sym("and"), sym("sbl"), 1n], 0n], [sym("!="), sym("rel"), 0n]],
            [
              sym("let"),
              [[sym("now"), sym("i64"), [sym("call"), "rt_w1s_now_ns"]]],
              [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 144n, 0n],
              [
                sym("store"),
                sym("i64"),
                [sym("i64->ptr"), sym("w")],
                32n,
                [sym("if"), [sym("<"), sym("now"), 0n], 1n, [sym("+"), sym("now"), sym("rel")]]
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
                  [sym("and"), sym("sbl"), -2n],
                  sym("w"),
                  sym("fd"),
                  [sym("and"), sym("sbl"), 1n]
                ]
              ]
            ],
            [
              sym("if"),
              [sym("or"), [sym("=="), sym("rc"), -1000n], [sym("=="), sym("rc"), -105n]],
              [sym("ret"), [sym("fix-word"), 0n]]
            ],
            [
              sym("if"),
              [
                sym("and"),
                [sym("=="), sym("rc"), -2000n],
                [
                  sym("!="),
                  [sym("and"), [sym("load-acq"), sym("i64"), [sym("i64->ptr"), sym("tslot")], 8n], 131072n],
                  0n
                ]
              ],
              [sym("set!"), sym("rc"), -1n]
            ],
            [sym("call-void"), "rt_acr_tcp_fd_put", sym("th")],
            [sym("if"), [sym("=="), sym("rc"), -2000n], [sym("ret"), [sym("data"), "acr_d_reactor_empty"]]],
            [sym("if"), [sym("<="), sym("rc"), 0n], [sym("ret"), [null]]],
            [
              sym("let"),
              [[sym("out"), sym("val"), [sym("call"), "rt_w1s_str_from_buf", sym("stg"), sym("rc")]]],
              [sym("ret"), sym("out")]
            ]
          ]
        ]
      ]
    ]
  ];
}

/**
 * Return the SEND routines: staged chunk loop, the write hook and the synchronous tail
 * that finishes a write whose ring retired mid-transfer without resending any byte.
 */
// local
function xaAcrUpbSendRoutines(): unknown {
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
            [sym("load"), sym("i64"), [sym("i64->ptr"), [sym("-"), [sym("val->i64"), sym("data")], 2n]], 8n]
          ],
          [sym("cap"), sym("i64"), [sym("if"), [sym(">"), sym("slen"), 4096n], 65536n, 4096n]],
          [sym("w"), sym("i64"), [sym("ptr->i64"), [sym("alloca"), 208n]]],
          [sym("lk"), sym("i64"), sym("sb")],
          [sym("off"), sym("i64"), 0n],
          [sym("deadline"), sym("i64"), -1n],
          [sym("first"), sym("i64"), 1n]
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
              [sym("sent"), sym("i64"), 0n]
            ],
            [
              sym("memcpy"),
              [sym("i64->ptr"), sym("stg")],
              [
                sym("i64->ptr"),
                [sym("+"), [sym("+"), [sym("-"), [sym("val->i64"), sym("data")], 2n], 16n], sym("off")]
              ],
              sym("chunk")
            ],
            [
              sym("while"),
              [sym("<"), sym("sent"), sym("chunk")],
              [
                sym("let"),
                [[sym("rel"), sym("i64"), 0n], [sym("dl"), sym("i64"), 0n]],
                [
                  sym("if"),
                  [sym(">"), sym("tmo_ms"), 0n],
                  [
                    sym("if"),
                    [sym("!="), sym("first"), 0n],
                    [
                      sym("set!"),
                      sym("rel"),
                      [sym("*"), [sym("if"), [sym(">"), sym("tmo_ms"), 86400000n], 86400000n, sym("tmo_ms")], 1000000n]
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
                [sym("set!"), sym("first"), 0n],
                [sym("if"), [sym("<"), sym("dl"), 0n], [sym("ret"), [sym("+"), sym("off"), sym("sent")], 1n]],
                [
                  sym("if"),
                  [sym("=="), sym("lk"), 0n],
                  [
                    sym("let"),
                    [[sym("b"), sym("i64"), [sym("call"), "rt_acr_upb_begin", sym("fd")]]],
                    [
                      sym("if"),
                      [sym("=="), [sym("and"), sym("b"), 1n], 0n],
                      [
                        sym("progn"),
                        [sym("if"), [sym("!="), sym("b"), 0n], [sym("call-void"), "rt_spin_unlock", sym("b")]],
                        [sym("ret"), [sym("+"), sym("off"), sym("sent")], 2n]
                      ]
                    ],
                    [sym("set!"), sym("lk"), [sym("and"), sym("b"), -2n]]
                  ]
                ],
                [sym("call-void"), "rt_acr_upb_fill", sym("w"), sym("fd"), sym("th"), 26n, sym("rel"), sym("dl")],
                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 184n, [sym("+"), sym("stg"), sym("sent")]],
                [sym("store"), sym("i64"), [sym("i64->ptr"), sym("w")], 192n, [sym("-"), sym("chunk"), sym("sent")]],
                [
                  sym("let"),
                  [[sym("rc"), sym("i64"), [sym("call"), "rt_acr_upb_park", sym("lk"), sym("w")]]],
                  [sym("set!"), sym("lk"), 0n],
                  [
                    sym("if"),
                    [
                      sym("and"),
                      [sym("!="), sym("rel"), 0n],
                      [sym("=="), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 144n], 0n]
                    ],
                    [sym("set!"), sym("deadline"), [sym("load"), sym("i64"), [sym("i64->ptr"), sym("w")], 32n]]
                  ],
                  [sym("if"), [sym("=="), sym("rc"), -1000n], [sym("ret"), [sym("+"), sym("off"), sym("sent")], 2n]],
                  [sym("if"), [sym("<="), sym("rc"), 0n], [sym("ret"), [sym("+"), sym("off"), sym("sent")], 1n]],
                  [sym("set!"), sym("sent"), [sym("+"), sym("sent"), sym("rc")]]
                ]
              ]
            ],
            [sym("set!"), sym("off"), [sym("+"), sym("off"), sym("chunk")]]
          ]
        ],
        [sym("ret"), sym("off"), 0n]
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
            [sym("load"), sym("i64"), [sym("i64->ptr"), [sym("-"), [sym("val->i64"), sym("data")], 2n]], 8n]
          ],
          [sym("off"), sym("i64"), sym("off0")],
          [sym("deadline"), sym("i64"), -1n]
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
                [sym("+"), [sym("+"), [sym("-"), [sym("val->i64"), sym("data")], 2n], 16n], sym("off")]
              ],
              [
                sym("rc"),
                sym("i64"),
                [
                  sym("sys"),
                  sym("sendto"),
                  sym("fd"),
                  sym("p"),
                  [sym("-"), sym("slen"), sym("off")],
                  16448n,
                  0n,
                  0n
                ]
              ]
            ],
            [sym("if"), [sym("=="), sym("rc"), -4n], [sym("continue")]],
            [
              sym("if"),
              [sym("=="), sym("rc"), -11n],
              [
                sym("let"),
                [[sym("wdl"), sym("i64"), -1n]],
                [sym("if"), [sym("=="), sym("tmo_ms"), 0n], [sym("ret"), -1n]],
                [
                  sym("if"),
                  [sym(">"), sym("tmo_ms"), 0n],
                  [
                    sym("let-mv"),
                    [[sym("d2"), sym("i64")], [sym("w2"), sym("i64")]],
                    [sym("call"), "rt_acr_net_wait_dl", sym("deadline"), sym("tmo_ms")],
                    [sym("set!"), sym("deadline"), sym("d2")],
                    [sym("set!"), sym("wdl"), sym("w2")]
                  ]
                ],
                [
                  sym("if"),
                  [sym("and"), [sym(">"), sym("tmo_ms"), 0n], [sym("<"), sym("wdl"), 0n]],
                  [sym("ret"), -1n]
                ],
                [
                  sym("if"),
                  [
                    sym("<="),
                    [sym("call"), "rt_acr_reactor_wait_fd_dl", sym("fd"), 4n, sym("wdl"), [sym("+"), sym("th"), 1n]],
                    0n
                  ],
                  [sym("ret"), -1n]
                ],
                [sym("continue")]
              ]
            ],
            [sym("if"), [sym("<="), sym("rc"), 0n], [sym("ret"), -1n]],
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
          [sym("load-acq"), sym("i64"), [sym("i64->ptr"), [sym("sym-addr"), "acr_uring_pbuf_on"]], 0n],
          0n
        ],
        [sym("ret"), [sym("fix-word"), -8n]]
      ],
      [
        sym("let*"),
        [
          [
            sym("slen"),
            sym("i64"),
            [sym("load"), sym("i64"), [sym("i64->ptr"), [sym("-"), [sym("val->i64"), sym("data")], 2n]], 8n]
          ],
          [sym("big"), sym("i64"), [sym("if"), [sym(">"), sym("slen"), 4096n], 1n, 0n]],
          [sym("sbuf"), sym("i64"), [sym("ptr->i64"), [sym("alloca"), 4096n]]]
        ],
        [
          sym("if"),
          [
            sym("or"),
            [sym("=="), sym("tmo_ms"), 0n],
            [sym("=="), sym("slen"), 0n],
            [sym(">"), sym("slen"), 1048576n],
            [sym("=="), [sym("call"), "rt_acr_upb_stream_p", sym("th")], 0n]
          ],
          [sym("ret"), [sym("fix-word"), -8n]]
        ],
        [
          sym("let"),
          [
            [
              sym("stg"),
              sym("i64"),
              [
                sym("if"),
                [sym("!="), sym("big"), 0n],
                [sym("sys"), sym("mmap"), 0n, 65536n, 3n, 34n, -1n, 0n],
                sym("sbuf")
              ]
            ]
          ],
          [
            sym("if"),
            [sym("or"), [sym("<="), sym("stg"), 0n], [sym("u>"), sym("stg"), -4096n]],
            [sym("ret"), [sym("fix-word"), -8n]]
          ],
          [
            sym("let"),
            [[sym("sbl"), sym("i64"), [sym("call"), "rt_acr_upb_begin", sym("fd")]]],
            [
              sym("if"),
              [sym("=="), [sym("and"), sym("sbl"), 1n], 0n],
              [
                sym("progn"),
                [sym("if"), [sym("!="), sym("sbl"), 0n], [sym("call-void"), "rt_spin_unlock", sym("sbl")]],
                [sym("if"), [sym("!="), sym("big"), 0n], [sym("sys-void"), sym("munmap"), sym("stg"), 65536n]],
                [sym("ret"), [sym("fix-word"), -8n]]
              ]
            ],
            [
              sym("let-mv"),
              [[sym("off"), sym("i64")], [sym("status"), sym("i64")]],
              [
                sym("call"),
                "rt_acr_upb_send_loop",
                [sym("and"), sym("sbl"), -2n],
                sym("th"),
                sym("fd"),
                sym("data"),
                sym("tmo_ms"),
                sym("stg")
              ],
              [sym("if"), [sym("!="), sym("big"), 0n], [sym("sys-void"), sym("munmap"), sym("stg"), 65536n]],
              [
                sym("let"),
                [
                  [
                    sym("total"),
                    sym("i64"),
                    [
                      sym("if"),
                      [sym("=="), sym("status"), 0n],
                      sym("off"),
                      [
                        sym("if"),
                        [sym("=="), sym("status"), 2n],
                        [sym("call"), "rt_acr_upb_send_sync", sym("th"), sym("fd"), sym("data"), sym("off"), sym("tmo_ms")],
                        -1n
                      ]
                    ]
                  ]
                ],
                [sym("call-void"), "rt_acr_tcp_fd_put", sym("th")],
                [
                  sym("ret"),
                  [
                    sym("if"),
                    [sym(">="), sym("total"), 0n],
                    [sym("fix-word"), [sym("shl"), sym("total"), 3n]],
                    [null]
                  ]
                ]
              ]
            ]
          ]
        ]
      ]
    ]
  ];
}

/** Return every completion I/O Alien-S v2 form, appended to the reactor's form list. */
export function xaAcrUpbRoutines(): unknown {
  return xaAppendFast(
    xaAcrUpbDataForms(),
    xaAppendFast(
      xaAcrUpbRingRoutines(),
      xaAppendFast(
        xaAcrUpbStashRoutines(),
        xaAppendFast(
          xaAcrUpbCqeRoutines(),
          xaAppendFast(
            xaAcrUpbCancelRoutines(),
            xaAppendFast(xaAcrUpbOpRoutines(), xaAppendFast(xaAcrUpbReadRoutines(), xaAcrUpbSendRoutines()))
          )
        )
      )
    )
  );
}

/** Return the exact signature allowlist for every routine in xa-acr-upb-routines. */
export function xaAcrUpbExpectedSigs(): unknown {
  return [
    ["rt_acr_upb_choose", null, ["i64"]],
    ["rt_acr_upb_setup", ["i64"], ["i64"]],
    ["rt_acr_upb_free", ["i64"], null],
    ["rt_acr_upb_recycle_locked", ["i64", "i64"], null],
    ["rt_acr_upb_ent", ["i64", "i64"], ["i64"]],
    ["rt_acr_upb_pinned", ["i64", "i64"], ["i64"]],
    ["rt_acr_upb_sqe_locked", ["i64", "i64", "i64"], ["i64"]],
    ["rt_acr_upb_put_sqe", ["i64", "i64", "i64"], ["i64"]],
    ["rt_acr_upb_push_locked", ["i64", "i64", "i64", "i64"], null],
    ["rt_acr_upb_take_locked", ["i64", "i64", "i64", "i64"], ["i64"]],
    ["rt_acr_upb_forget_locked", ["i64", "i64", "i64"], ["i64"]],
    ["rt_acr_upb_ms_cqe_locked", ["i64", "i64", "i64", "i64", "i64", "i64"], ["i64"]],
    ["rt_acr_upb_deliver_locked", ["i64", "i64", "i64", "i64"], ["i64"]],
    ["rt_acr_upb_find_locked", ["i64", "i64", "i64", "i64"], ["i64"]],
    ["rt_acr_upb_cqe_locked", ["i64", "i64", "i64", "i64", "i64", "i64"], ["i64"]],
    ["rt_acr_upb_cancel_locked", ["i64", "i64", "i64"], null],
    ["rt_acr_upb_retire_locked", ["i64", "i64", "i64"], ["i64"]],
    ["rt_acr_upb_test_stat", ["i64"], ["i64"]],
    ["rt_acr_upb_begin", ["i64"], ["i64"]],
    ["rt_acr_upb_park", ["i64", "i64"], ["i64"]],
    ["rt_acr_upb_token_locked", ["i64", "i64", "i64"], ["i64"]],
    ["rt_acr_upb_stream_p", ["i64"], ["i64"]],
    ["rt_acr_upb_fill", ["i64", "i64", "i64", "i64", "i64", "i64"], null],
    ["rt_acr_upb_recv_locked", ["i64", "i64", "i64", "i64"], ["i64"]],
    ["rt_acr_upb_read", ["i64", "i64", "i64", "i64"], ["val"]],
    ["rt_acr_upb_send_loop", ["i64", "i64", "i64", "val", "i64", "i64"], ["i64", "i64"]],
    ["rt_acr_upb_send_sync", ["i64", "i64", "val", "i64", "i64"], ["i64"]],
    ["rt_acr_upb_write", ["i64", "i64", "val", "i64"], ["val"]]
  ];
}

/**
 * Return the trailing uring-only .data IR: the issuer-rejection counter and the requested
 * buffer count. Emitters place it after all other data so no epoll offset moves.
 */
export function xaAcrUpbUringDataIr(): unknown {
  return reverse(xaAsm(null, label("acr_uring_eexist"), quadData(0n), label("acr_uring_pbuf_on"), quadData(0n)));
}


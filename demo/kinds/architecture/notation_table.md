# Notation table: ICAL architecture figure

Source: Zhu, Gao, Zhao, "ICAL: Implicit Character-Aided Learning for Enhanced Handwritten Mathematical Expression Recognition", ICDAR 2024, arXiv:2405.09032v4. No codebase was read (offline demo); nothing below comes from code.

| In the figure | Meaning | Source |
| --- | --- | --- |
| DenseNet Encoder | visual encoder | Sec. 3.1; Fig. 2 |
| **V**<sub>*feature*</sub> (1/16 size) | visual feature, H/H0 = W/W0 = 1/16 | Sec. 3.1 |
| Transformer Decoder with ARM | decoder with the Attention Refine Module (from CoMER) | Sec. 3.2 title |
| self-attention, coverage attention, FFN | the decoder's three modules | Sec. 3.2 ("Self-Attention Module, Coverage Attention Module, and Feed-Forward Network") |
| ×3 layers | 3-layer decoder | Sec. 4.3 |
| **E**<sub>*feature*</sub> | decoder output | Eq. 7; Sec. 3.4 |
| ICCM, self-attn + FFN | Implicit Character Construction Module: one masked self-attention layer and an FFN | Sec. 3.3; Eq. 8 |
| **I**<sub>*feature*</sub> | ICCM output | Eq. 8; Sec. 3.4 |
| Fusion Module | merges **E**<sub>*feature*</sub> and **I**<sub>*feature*</sub> | Sec. 3.4 |
| **F** = **f**<sub>*att*</sub> ⊙ **E**<sub>*feature*</sub> + (1 − **f**<sub>*att*</sub>) ⊙ **I**<sub>*feature*</sub> | weighted fusion | Eq. 10 |
| ℒ = ℒ<sub>*Initial*</sub> + ℒ<sub>*Implicit*</sub> + ℒ<sub>*Fusion*</sub> | total loss | Eq. 11 |
| ℒ<sub>*Initial*</sub> on the decoder output; ℒ<sub>*Implicit*</sub> on the ICCM sequence; ℒ<sub>*Fusion*</sub> on the fused prediction | where each loss attaches | Sec. 3.5; Sec. 4.5 (ablation text) |
| implicit characters ^ _ { } | the four implicit characters | Sec. 1; Sec. 3.3 |
| B _ { m + 1 } → ‹s› _ { ‹s› ‹s› ‹s› } | target LaTeX and its implicit sequence | Sec. 3.3 (worked example); Fig. 2 |
| ‹s› = space token | the paper's `<s>` (abbreviation of `<space>`, Fig. 3 caption) | Fig. 3 caption. Drawn as ‹s› with single guillemets because the preview renderer double-escapes `<` (see review_log.md); in .pptx and .drawio it could be changed back to `<s>` |
| "weighted cross-entropy, rare tokens weigh more" (variant B only) | weight 1 + log(1 + 1/(f + ε)) per token | Eq. 12–13 |
| "standard (as in CoMER)" wording (variant B legend says "standard module") | the encoder and decoder follow CoMER | Sec. 3.2, Sec. 4.4 |

Conflicts inside the paper, reported rather than resolved:

1. ARM is "Attention Refine Module" in Sec. 3.2 and "Attention Rectifying Module" in Sec. 4.3. The figure writes only "ARM".
2. Loss names: Eq. 11 writes ℒ<sub>*Fusion*</sub> and ℒ<sub>*Implicit*</sub>; the text writes L<sub>fusion</sub> and Eq. 12 L<sub>implicit</sub>. The figure follows Eq. 11.
3. Subscript style: Eq. 9–10 set *feature* in italics, the prose upright. The figure follows the equations.

Left out on purpose: image and word position encodings, the decoder's autoregressive token input, bidirectional training, the coverage-attention internals (the authors' own Fig. 2 has them). d_model = 256, 8 heads and other hyperparameters (Sec. 4.3) are true but not needed for the message.

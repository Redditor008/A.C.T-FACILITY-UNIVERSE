# The Corpus-Derived Rulings Pass — 2026-12-24

Owner directive for this pass: derive every remaining ruling from the corpus itself, by
reading it, not by asking. The reading was done first, across the continuity policy, the
eleven archive/live pairs, the five live Revision Notes, the Fracture Containment Index,
the O5 census, the ITHYOS measurement set and the story twins. Every ruling below cites
what the corpus says. No owner consultation was needed; the three findings still open are
open because the corpus genuinely cannot answer them, not because nobody read it.

## The archive-pair ruling (OD-2, F-08)

Policy 2.3 says archive copies should normally match the doctrine they mirror, and that
drift is a maintenance issue unless Central Archive explicitly declares it intentional.
The corpus declares its intent in two places.

First, five live doctrines (the Classification Manual, Divisions and Operational Life, the
GOI Registry, Historical Origin and Abyss, and Internal Structure and Reality) each carry a
live Revision Note stating that the archived edition is retained as evidence of the form the
doctrine once had, is not the source of record, and was re-wrapped without rewriting a
sentence of doctrine or adding a fact. Those five archives are frozen evidence by the live
text's own declaration, and each now carries an Archive Standing declaration saying so in
its header.

Second, the Vault and UFD intake archives carry Vault Status: Sealed and are the
archivist's rehousing of the intake-era standard, and their deltas are their rehousing
wrappers. Each now carries a Vault Status Note declaring the snapshot frozen evidence.

The RCT Format and Standard Format archives had no declaration and real drift, so the
default mirror rule applied and their bodies were re-synced to the live editions word for
word, with the archive header, contents block and Archive Note kept. The Internal Structure
archive and the Class Reference archive were already within five percent and carry mirror
Sync Declarations. Every one of the eleven archive headers now states its rule inside the
header window the detectors read, and OD-2 reads all eleven stated.

## The measurement split (R4-14, R4-02)

The vault archive's simpler measurement sentence had no documentation anywhere, and every
other ITHYOS record carries the precise formulation, so the smoothing was repaired: the
vault archive now reads measured up to 10 kilometers, with total length believed 10
kilometers or more, like its own live record and the intake record. The modern-standard
archive keeps its simpler sentence deliberately: the live modern record explains the F-xxxx
shorthand in its own text and is a strict superset of the archive, which is R4-02's
documented planned drift, and the archive's standing declaration marks it frozen evidence
under policy 2.3's declared-drift exception. The finding's two offered outcomes were applied
separately, on the evidence each pair carries.

## R2-06 and R3-08

The BLANK record's filing pair BL is now listed in the live reference's Fracture Index,
derived from the record's own index fields (UNAUTHORED containment, NONE sub-threat, XXXX
permanent redaction), and the Class Reference archive carries the same entry. The Internal
Structure doctrine now states the seat convention in live and archive editions: the council's
name is not a count, the recorded census spans O5-1 through O5-8, and no file states the
total seat count. The O5 census the passage cites is the corpus's own (O5-1 forty-eight
mentions, O5-3 ten, O5-4 four, O5-7 two, in Un-Monkey-Paw-AFD-OB-338).

## F-09 and B2

All twenty-one story twins were regenerated from their live Markdown editions with the house
converter, which repairs the Chapter-01 prose loss the reading confirmed: the old Chapter-01
twin dropped the sentence beginning when something in the archive refused to line up, which
is check 6 (6) maintenance error, not rewording. The drift gate is re-baselined from ten
percent to two percent, and both the gate and the F-09 detector now measure content words on
both sides, because the twin strips markup by design and a raw token count measures markup,
not prose. The link rule is mirrored too: an md link's URL is not counted on the md side,
since the twin renders the label only.

## The converter repairs the regeneration surfaced

Regenerating the archives and the index showed two things the old twins had been rendered
by a lost converter generation and the current one no longer did. First, a single token
wider than its table column pushed whole box rows past the house line width, so the engine's
wrap now hard-breaks over-wide tokens at the boundary, which is the rendering the surviving
old twin demonstrates. Second, bare dash lines, whether md horizontal rules or fence-art
separators, rendered as bare md rules in the twin; the house rendering is a plus-terminated
rule spanning the house width, which is also what the old twin shows. Both behaviours are
restored in the tool, not dodged in the gates, and every regenerated twin reads widest 118
or less at zero markup lines.

## The instrument changes, declared

f08() now reads each archive's declared kind. Frozen-declared archives are exempt from
mirror parity, which is policy 2.3's declared-intentional exception doing exactly what it
says; mirror-declared archives are measured with their declaration block excluded, because
the declaration is the header the policy requires and not mirrored doctrine text. r406(),
r409(), od1() and r414() now carry the derivation in their messages: the Archive Note
formula is a house voice across ninety-two records, the Site-04 claim is single-source and
uncorroborated with the exhaustive search recorded, the date-shift rule is derived-not-stated
under the section 2.12 and section 5 crossover rules, and the vault and modern pairs part
ways on their own documentation.

## The verification run

measure_review_findings.py reads seventy-three findings: sixty-seven fixed, three open, two
false, one partial, zero stale. ci_check.py reads fifty defect keys, all zero. gate_audit.py
tests fifty-one gates, fifty-one fired, zero blind. Every regenerated twin is at or under
the house width with zero markup lines, and no touched md file gained a line over one
hundred and eighteen characters.

## Open

OD-1 (the corpus states no date-shift rule and writing one is a creative act; the owner can
declare one), R2-09 (writing an ENTROPY, INVERTED filed example is a creative act), R4-06
(the production-language phrase is a house voice question the report itself gates to the
owner), R4-09 (the single-source Site-04 claim needs the owner's confirmation of placement,
number of blooms and chronology). F-17 and F-18 stay false. The mechanical list is empty;
the next pass waits on a ruling.

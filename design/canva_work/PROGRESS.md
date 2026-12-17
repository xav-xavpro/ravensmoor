# Placement objets Canva (Ravensmoor)
Méthode: planche 4x4 (generate-image) -> remove-background -> insert_fill à taille S puis resize_element+crop_media (place.py stage 1/2, boxes.py pour bbox depuis l'aperçu 200px).
- 03 Salle à manger DAHdJk5bWJA (page PBPm9FXpqZzn8wRW): 10 + 9 objets. Reste: cloche à fromage, chat endormi, boîte à cigares (réutiliser fumoir sheet MAHdKPtVcVw box1). G = déjà dans le décor.
- 05 Fumoir DAHdKHPSxSo: 16 objets (sheet MAHdKPtVcVw). Reste: chapeau melon, sonnette de service (cordon). Autres déjà dans décor.
Sheets: salleA MAHdKPI6Wj4 (3x3), fumoir MAHdKPtVcVw (4x4)
Décor media: fumoir MAHdKN_0rsE. Raw: github xav-xavpro/ravensmoor/d9701d8.../design/rooms_new/<id>_bg.png
AI ops utilisés: 2 gen + 2 bg = 4 (+20 avant pour test)
- 06 Boudoir DAHdKI7KzxQ: 16 objets (sheet MAHdKB6HbhI, décor MAHdKHpwAm4). Reste: carnet de bal, coffret à bijoux, broche camée, miroir à main, pékinois porcelaine (capeline/lettres/lampe/paravent/robe déjà dans décor).
  Ids objets boudoir (à supprimer quand on copie ce design pour la pièce suivante): LBg0SQmlvBJdKS9k LBRPBgrN172bQCtN LBnkMf0zTBcMdhrg LByMzsWqqnpcYc0K LB968wq8HZmhjpYK LBS3264gBpTQqkvQ LBkNJcjmwHym8Vlr LBWsclbGFz9GC3K2 LBKlFZFwxTjlLJMP LBYpwQdRR7YnmT72 LB56V2gHFRL6th6P LBQ0Bbkx6PtcpCrP LB5B37v0jD0QZqbg LBwmnsKl8gztZjJF LBv3M8ZDzFVS68dh LBvY5Gs5xv6fM8XF
Chaque pièce: copy-design du précédent -> read open_transaction -> 1 edit (titre, update_fill fond, delete anciens, insert) -> 1 edit (stage 2 via ids.sh) -> commit.
AI ops cumulés depuis la demande: 6 (3 gen + 3 bg)
office ids: LBN58KcGzZvR96v1 LBdpQ2FMqZn66mKW LB8BzgKKvWnnRJwL LBHT4p2RxVG2CRrP LBqdvgggdV6xvBc9 LBXnM6NxwrlCC7pV LB3xlNdDnB0R6Xy9 LBlRQWRWYPHMhDr4 LBklxh2b9D062SPq LBSjwSYXCffVmYXM LBRj58KRMXTQBhFK LBDl2styNs3QcPbk LBBtYRQHgCVcbHrs LBw1S97TMJks5x1N LB2sM1sJCtdnDjkx LB7g3c33csRQVf9d
- 08 Office DAHdKGJDnu0: 16 objets (sheet MAHdKCBt_4o, décor MAHdKLhW1m0). Ids ci-dessus ("office ids"). Reste: tire-bottes, boîte de chandelles, souris, boîte à couteaux.
AI ops cumulés: 8 (4 gen + 4 bg). Prochaine: 11 Orangerie (copier DAHdKGJDnu0, supprimer office ids).
Mix sheet à faire plus tard: cloche à fromage, chat endormi, chapeau melon, cordon sonnette, carnet de bal, coffret à bijoux, broche camée, miroir à main, pékinois porcelaine, tire-bottes, boîte de chandelles, souris, boîte à couteaux (+ réutiliser boîte à cigares fumoir pour salle).
orangerie design DAHdKJckiEA edit https://www.canva.com/d/ooAh6Ix2MRTrsmc décor MAHdKAxkIM0
orangerie ids: LBT1D98lRkK0fQkC LBtgmK6dHGp7Vy9C LBK2k5HqWPqMK7D1 LBc6GMgxTlsQGqCx LB9f5TwhYjTWXp95 LBxnWBLDlFLjx5QY LBf4QXclldMWHS84 LBHRFcptHWrffZ0c LBkgv8P5bKqF2z0d LB9nVjqTkDZg9J0b LB7Z0T3ZkybQZ9pX LBPT22g46gk9btch LBmpdL9HJv3w2fnj LBzCXYNmFDn1YqJy LBwldv5YdN68N6zp LBW5H3ncqK5J67FW
- 11 Orangerie DAHdKJckiEA (https://www.canva.com/d/ooAh6Ix2MRTrsmc): 16 objets OK (sheet MAHdKGHKSFU). Reste: escargot, ruche paille, bobine raphia.
AI ops cumulés: 10. Prochaine: 13 Écuries (copier DAHdKJckiEA, supprimer "orangerie ids").
ecuries design DAHdKKxshcc edit https://www.canva.com/d/pwcejANFkQ9JHy- décor MAHdKAaeYE4
ecuries ids: LBczQcj28QWZvDrp LBTdDZtKLY1XXd81 LBTZ7zwnm66lbdq6 LBQxrdZq6d59Tnf9 LBF1087Qgw9ctTmD LBK5V851NThVP2pH LB4jWTHwBqdr4dpX LBtFCzz5v35LkBNc LB2GGcKbkvmvpnlm LB3w7c1nFlrF4DnN LBL5nMg5mjZJlMd9 LBG9PfKzzN2NVRlR LBsK74z4wKRH7RFn LBqVMQ4vJzCG9BJW LBnyLy0H8sLkW80b LBGw52DvNwMnPjQ6
- 13 Écuries DAHdKKxshcc (https://www.canva.com/d/pwcejANFkQ9JHy-): 16 objets OK (sheet MAHdKE9kmgI). Reste: bottes d'équitation, almanach, tabouret à traire, lanterne tempête éteinte.
AI ops cumulés: 12. Prochaine: 14 Garage (copier DAHdKKxshcc, supprimer "ecuries ids").
garage design DAHdKNsV2a8 edit https://www.canva.com/d/AB7g3-P9h8oQmMa décor MAHdKNY104U
garage ids: LB3xGcvdF7KfRvwB LBkknV2zMvHDHxXR LB0BfVnxHqlqY8Zh LBQxLQsh6nv9DD0x LBGBY68jxrsFn3rp LBqlYs53CpQF1xDS LBbPqs74qxF8DFbV LBHJYHFwBhvJ64y3 LBqD30X94JtL7HSW LBTdHxP7kZy7Zzhq LBPZtQzYZ4BZW4Jb LBfv80qtNmDj9Kjm LBtfCmwhVLfdY3bn LB05KrRq7FdT5p7Y LBbQ0DzhLwGhwY3v LBfD7shvWFM9z8Ms LBn1zgbxlcCls7YS
- 14 Garage DAHdKNsV2a8 (https://www.canva.com/d/AB7g3-P9h8oQmMa): 17 objets OK (sheet MAHdKXyWrQw + entonnoir office). Reste: chaîne, boîte à outils, panier pique-nique, chambre à air.
AI ops cumulés: 14. Prochaine: 15 Vieux pont (copier DAHdKNsV2a8, supprimer "garage ids").
pont design DAHdKTmt_SE edit https://www.canva.com/d/4Scy9ViHmZoXAxw décor MAHdKSouAYM
pont ids: LBcfXb6ZfPNGPcwr LBNFVP1q739Rv8Nj LB7rvdqQd0SBLbms LBDRTP8377F02gTJ LB8VrT894TjB1X4b LBkh8ZHMfcd5QcP6 LBTBnBFrVJ7n1b4f LBq4lXvcmWj2tHHz LBTnbF72Sbn4ZdLd LBPdD6ZsxgfWJQlP LBjx2L95ywWc5S9s LBRY1bxskTC2T6Xq LBT2cr39qHSc91Cq LBwQnMtsSDmxbRzq LBP6j0lWGK7RWDfH LBHqjkydF6JTT8f8
- 15 Vieux pont DAHdKTmt_SE (https://www.canva.com/d/4Scy9ViHmZoXAxw): 16 objets OK (sheet MAHdKXz0-E0). Reste: panneau route inondée (décor a un panneau).
AI ops cumulés: 16. Prochaine: 16 Chapelle (copier DAHdKTmt_SE, supprimer "pont ids").
chapelle design DAHdKRdsErg edit https://www.canva.com/d/PSEQPEyGUTYYZ5R décor MAHdKb7fdwc
chapelle ids: LBZ8FWyfNwF6ypLz LBTf8cht2zdP6TcC LBVdpq6KdZxYYGHb LBVykpDYrrdffcYh LBTNBqwDTPWxRPcj LBkj6GcMM8mv67Z5 LB3m2QWcxdpYjnF9 LB6t26gs0dHD9KBj LBXq7zw2SVyhkLGH LBhB9GfMDSrtDX6Z LB2SXPdYj5GD77Np LBq4bJMXCSL5VTY2 LBDjQhPljfyhCJ1Z LBzhh5yfcbTkbflM LBpxnHpmsKfCR9dx LB5kmTZ0PmcRX83D LBZ0TngMt0zdsVYF LBM4tK6rfS9f1prd
- 16 Chapelle DAHdKRdsErg (https://www.canva.com/d/PSEQPEyGUTYYZ5R): 18 objets OK (sheet MAHdKeIPllM + arrosoir orangerie + allumettes fumoir).
AI ops cumulés: 18. Prochaine: 18 Glacière (copier DAHdKRdsErg, supprimer "chapelle ids").
glaciere ids: LBb1Y4VGSPMM1yfm LByz9H9C5W11l7lV LBP5MY27hnzNw1td LB6zprXq4L4vRkws LBKLbHVp0B0rq6Ft LBL5zs6hGF0Xjrhw LB0P5zGPFmHzmSlP LBVBC0pb79m7KgJh LBtrs6m0MM6xYVKl LBhzJwCNfsPMPhp9 LByk5cScHHz3NT0Y LB0W4nCMDYG4GH5z LBHyKYq2HDJRv4Df LB2WXnpGrNvCB8jy LBChthYgkTfb8sxf LBcFwM6t9GVhKGl4 LBz0p7Kd7FmxXgvP LBgnk1NJd8mZplP2
- 18 Glacière DAHdKawbxBw (https://www.canva.com/d/NHqr-5jpbsgVv1e): 18 objets OK (sheet MAHdKcZrSwQ ; box15 = cloche à fromage pour la salle à manger [0.76,0.75,0.205,0.22]).
AI ops cumulés: 20. Prochaine: 19 Pavillon de chasse (copier DAHdKawbxBw, supprimer "glaciere ids").
pavillon ids: LBd2trfXNMYwlrjS LB62TZlsxmSf5vhl LBg4HvlbBMPk2zqp LBvcCTzr9KGs3G9c LBzcsjXKr8SMnSjW LBf2RxVqJy78jQDv LBq4NN1sjJ3d3WSw LBLdYdyRKyh5r78N LBzCRpkJ1hbYdr4B LBsGCkDp5wyBQcC9
- 19 Pavillon DAHdKSxADyc (https://www.canva.com/d/fy_Gm7Gj7a0PGev): 10 objets (sheet MAHdKQ0CXS0 ; cases 10-15 = chat(salle), melon(fumoir), pékinois, coffret, camée, miroir (boudoir) à placer). AI ops: 22.
domestiques ids: LB8Vsll7sN1MmV9B LBfDKhzLfNKmXcjw LBr8gc4K8x1Z15NP LBH8B5dW0L6c0kG0 LB6jYXLg4p13Cx9B LBrvwFzgqSlQTW3B LBbBj5hJ8kVDzpCX LBqRSPvH6cvTtkhG LBRxHRD8S9W39PPm LB334lHRXmJPQ71V LBvXx7w1BbtHCyGP LBKNGK8XpQhbJ5VT LBgVsyLTLGsC5R57 LBF3Gx4hdKV04YN6 LBt0pGLVdPvL7VRD LBX231LmhMGR6SmJ
- 23 Domestiques DAHdKWMsT7M (https://www.canva.com/d/TYfmJry0a1x1019): 16 objets (sheet MAHdKTvGgHs; souris case15 réutilisable office). Reste: calendrier poste, image pieuse, parapluie, bouillotte. AI ops: 24.
verger ids: LBCZXHD756Hx042b LBtryy3c2nn4jnP8 LBMm3qktLD2Gg8mh LBFQwFCSnLvzgLCC LBN6lCMXzdWvJLHk LB6VTF80JW5kcpQc LBT80NBTD2gkwXwl LBVcb1yNYgH8H0RF LBFRgvRcnJbK06w1 LBx6xjLTyscN1LM5 LBznLTtwPhrj0vpS LBSwd6yXNRvLmJk1 LBNKHttZtcvjYXN4 LBcZ3QsSQ8ThKFDc LBfxcKCqkqjGk9yB LB0LgH8snLlS02V1
- 24 Verger DAHdKQCOkgI (https://www.canva.com/d/BVw2jQu5mWeri5i): 16 objets (sheet MAHdKfE9_98 ; cases 13 escargot, 14 carnet de bal, 15 raphia réservées orangerie/boudoir). AI ops: 26.
NOUVELLE CONSIGNE (Xavier 08/12 18:27): 30 objets par décor ; créer des objets absents de l'image pour compléter.
- 25 Labyrinthe: design DAHdLMB4qsQ (https://www.canva.com/d/LkLpCnlG8NglNME), décor MAHdLPHUKpA, jobs AaJXYGK3XLpQJWzIFHRlLQ (planche labyrinthe) + AaJXYGQ2IhaCPqGy2urv9w (planche extras polyvalente). AI ops: 28.
labyrinthe ids: LBfjzw7jnpNSTH6H LBZHVSFnTWfNdYXS LB6MY8q8q0gxxh7W LB8PDtKGJjTKy9xx LBRWZD3HwXvQ5dRn LBNrVM31jM7RYkwN LBRjHt6XKgC8Pjp5 LBklmhB42TqD9LV2 LBhqZJzywDMSpxfs LBDdxmh0FG7hbpJN LB6ftgPskJmw9QwJ LBcHXwq0HmzZSSfr LBnKj1DBLyvBwCQj LBC34mszXwh0qB5w LB5t0YktYnSZV1TM LBlLGxf7sYmp6PHV LBr7G2NCnrTKVrCW LBPSYWjLF2tSw5sm LBBRt5WFz9mHM697 LBXB5HKQLZlKPXmc LB9nLr0jSTLmkGgQ LBB7CNwdtktzjXV1 LBfdczCZZ4ftWdQy LBcwS37fDr6g3nqv LBFZh7GkRdYF0kBw LB8C5Mmlkhnx7FbC LBL9LDVB1hNRPB3l LBQKGGyKgd2yC8tQ LBWngV9VrNxRf3JH LBV4rMPbk80pM15V
- 25 Labyrinthe DAHdLMB4qsQ (https://www.canva.com/d/LkLpCnlG8NglNME): 30 objets OK. Planches: labyrinthe MAHdLOPORHo ; EXTRAS-1 MAHdLKRJ0mY (restants libres: case12 œuf bleu, case14 balle de cricket). AI ops: 30.
- 27 Abbaye: design DAHdLJVuRIc (https://www.canva.com/d/0akcwE_74GTfEpt), décor MAHdLAV0C3s, jobs AaJXYvFGjspW1qBDLBs5aw (abbaye) + AaJXYvJhaU_C1GH2ru5ZJQ (EXTRAS-2). AI ops: 32.
abbaye ids: LBq6PCp71jGgRMKG LBmQLR1QvfP85F5T LB1zWvGV1YvG9qMT LBSbwPP59V7MfBHH LB3YNxkXKcJlGJWK LBDz56YQ6lGy2Qfq LB7rb03l3qp4YRVr LB55mpyPFxsDPxnY LBBzjpT4Z5hvs3W8 LBLx5ZfVh9LgJl7G LBhmWC5fK8PvX4PV LB52ND3nPZTDQFDn LBnsMvtzlfzTDB5s LBt54z0YyXLBLTsp LBf961xbBjrTG311 LByGKqDk17tJcZ0h LBcTpwmQhcbl02mb LBK0b4PMHvHVvdqJ LBtqVYBTX3Ld3Kp4 LBcJm4ZpgK3wVtYF LBdDSvjDGkvwMv1n LB35L8458B3lmZs5 LBqJ3hyLs3D4p5C0 LB8JbxwHhNxry1b7 LBWf2RFdb5XYVNMY LB6QZz8tWPbflWRf LB0TQ6jhmYXnVxnh LBxJJ5my5Lm0nQDX LBbQhq4JJcf9tqCS LB09JFS5Vdcp30v4
- 27 Abbaye DAHdLJVuRIc (https://www.canva.com/d/0akcwE_74GTfEpt): 30 objets OK. Planches: abbaye MAHdLJVNsXE ; EXTRAS-2 MAHdLNuFYG0 (libres: 7 cloche à main, 8 briquet/tinderbox, 9 drap de laine, 10 garde d'épée, 11 sablier, 15 chope d'étain). AI ops: 34.
- 28 Pigeonnier: design DAHdLN2cMio (https://www.canva.com/d/dgSDc3hkfZCXQ1Z), décor MAHdLPskYyc, job AaJXZYGJXLfjDcZcj6RakQ. AI ops: 35.
pigeonnier ids: LBSWtxThBcdpYRww LBV18gSSLbKWbzTb LBG0gWSttTL0BL6m LBQzXRPv5qQXchy8 LB1RZxmcg1MVL2d7 LBmJj4nMmFcQRFS2 LBKc3v2jxtSFFBZl LBgwSl9wFXzDfZQk LBdnC5bP0fFjm0xS LB115NzV8KyDt7D2 LBNSRjF8k0SQHGPc LBp8lmvfnPkZxSqv LBydgKZdDmC8xh9f LBsCvSs0qH9y4l3w LBBxJnvWPTFmRjjl LB8yTxx3pQt0qZ3Y LBN5synDcX3Z1lcT LB0PGcBmpcM45dDf LBms2C9YQbGVHj3G LB9CY5sXRjSf2xhK LBJzkht4K8vkMxdd LB5WbdFVQvXHpBB5 LBNpGZrdHnf6k0CF LBR37fhgHzRQTk48 LBpW3QYR1WG9jkZS LBC7LKm7yzn2vySf LBglp1KnnFh2BlPz LBfs8JjYKzwPs5Hd LBHGgWMMSQ6yfw7g LBsh48fks72PL2BT
- 28 Pigeonnier DAHdLN2cMio (https://www.canva.com/d/dgSDc3hkfZCXQ1Z): 30 objets OK (planche MAHdLIlmQZA + réutilisations). AI ops: 36.
ÉTAPE SUIVANTE: compléter à 30 les décors 03,05,06,08,11,13,14,15,16,18,19,23,24 (actuellement 10-19 objets) avec de nouvelles planches d'objets absents des images.
== BACKFILL à 30 (demande Xavier 08/12 21:53) == plan dans backfill_plan.json (10 planches S1..S10), réutilisations: salle(chat pav10, cloche fromage glac15, boîte cigares fumoir1), fumoir(melon pav11), boudoir(pav12-15 + carnet de bal verger14 + lettre e1-4), office(souris dom15), orangerie(escargot verger13, raphia verger15), pavillon(chope e2-15, clé e1-10), verger(papillon e1-1, coccinelle e1-6, libellule e2-5, gland e2-6, grenouille e2-3).
jobs S1 AaJXcSVVc20KTwEsqJRI0A S2 AaJXcSZiQMtw_DLghXMVdQ S3 AaJXcSd464oBkCriNX_9yw S4 AaJXcSh2KSapOGPVRDXrRg S5 AaJXcSlxpPUwmctjleD8xA
jobs S6 AaJXcWO0t6yuMhrxgltuWA S7 AaJXcWSqlJPDX-a2pd_cPw S8 AaJXcWWyxLSfaHM24H76iw S9 AaJXcWbbjVVWzDiUOfYIqg S10 AaJXcWfcCVPPl4khxtIdIg
detoured S1 MAHdLEsCCnc S2 MAHdLEbvTtw S3 MAHdLOq2yb0 S4 MAHdLKKk-es (boxes in S*_boxes.json)
detoured S6 MAHdLNjxwOA S7 MAHdLK2ZCyc S8 MAHdLD0F0xo S9 MAHdLE59C8E S10 MAHdLHR1a04. AI ops: 55 (S5 en attente)
detoured S5 MAHdLKXjSBs. AI ops total: 56
bf salle ids: LBB85pbkpjDJPNmS LBmpS0hPsFRnXzqQ LBjWgQRjlHTSsWXv LBNxpFfpsjBqC682 LBk6Bdt12v7SHRW6 LBB3TfpBDJS5F4Gp LBwNstwyRXbGFV5b LBYs3JwFJnSpNWXk LBtdGR5yKlgLzlhk LBZBy4MxbBNlBWM2 LBkQDtgvH2k5RFHS
- BF salle 30/30 OK
bf boudoir ids: LBBfKslKlDT0Xm1y LBjVS0yy8BQnCz74 LBQpVR26vgvr0yh0 LBCm1wRYrHDjm9Jj LBTdcJt73plLlrMq LB826TywscvP24F9 LB8cxTPhr7FYPdSz LBGN83crcHf3K0G9 LBxK1SQWCB1Z2CLq LBvPzGbMlHk3mwmz LB8TSSlMV4b2nQqk LBK9HmnVyP5ccPTF LBGH5yS7nYQpjSCS LB1JHvky0PX0hWln
- BF boudoir 30/30 OK
bf fumoir ids: LBHghkS59jXDCyz1 LB0hcr72QsrR6T44 LBSSrb7fFk76YyjR LBYHhf3WPLnpqGqP LBLXlkRRSc7g2FMX LBMzHKGKt0vXk9d4 LBPzNzdXbVQ2t6r7 LBsLG51ZD1dsHHXq LBwVVFBMJP3cxy4N LB8pSGysQWrSj1bt LBLw1rgR6tkV070h LB07gsS8VxCjNkb4 LBqkdtrSBsrYp7t8 LBTFy1yVqDP3rfxy
- BF fumoir 30/30 OK
bf office ids: LB7p197Xpk36swH4 LBZSx5ZsvnCk95Ww LBb9v7rgpG5q8N3c LBx1mpjL6KVkkMxF LB9M8CGbcvBZt4JC LBB8Mk2DzDWwYDqV LBGlrqpvcsQctwhz LB5kTgcvQM4wMs0p LBBNY5cpptlK2h2S LBLdXvTvDZyW3FWW LBRQcWcm3Y5WTHMR LBWGzH93P2YMDWKr LB08KbhKgy1cggfY LB16cSxG8JZ5hVF9
- BF office 30/30 OK
bf orangerie ids: LByr2XS1bsCtGsdP LBl8F0xWB4CDHyCq LBJSF7wWxGKmL1xf LBqk6RNKH1vB7BhC LBsq2xVRRZZrVS88 LB8Ns0ZjYL3F1RcR LBlyPWYthQ6yyz2S LB36tS0jTtrLFngC LBwWD9QLZn8NC4ZL LB9XftT9pVs9NJng LBhYGrfM5TH8kQS3 LBDHbtDYtLB8bG50 LB7ddsK3WbLCHTmG LBC4cCMwZNRNx00G
- BF orangerie 30/30 OK
bf ecuries ids: LBgcpYk9jc98HNbp LBcQyXCwTFYzJlpV LBNBgvyL3gGQmVrk LB0Ylqn9jBdQszcJ LB5l0qS1FVgnqxLw LBgqXXsqPVffmtjq LBtYBvFWFR7XlVzm LBr9hVbq2ZDvpRHK LB53wZn54zmYRK9S LB4qKBZrmY7NPnHy LBQRXWnTZyKKDshN LBMC91F8hX4DZcYP LBh6GpQxSrX53ktf LB9ZTSzV19kgCjwM
- BF ecuries 30/30 OK
bf garage ids: LB2KdLTxbWxwhgZ7 LBg3KKWV4HCY4glX LBmVt0nTTLc3Hj5f LBcXXg823JlYPzGG LBnqV4Fm4ZQhv2ls LBxQVrkJwlz64XGn LBfBKx9Fcsq4BYjF LBqVxmKJJP0tBLch LBzX4TgCnSh5r4HB LBmBTscmN8mj5FgS LBYMjpcwQn2f4Jt7 LBsrPMF3QzF7MX9s LBHTC88yCDpmdFl8
- BF garage 30/30 OK
bf pont ids: LBhS9d7nf21601Sn LB5W9TS9RHWmL513 LBdL1kCM2XCtJZ7L LBthYW2cX4lDBsbF LBl7F9G2hSkG6Rnx LBj2CLkKjGcf2tLk LBQCZTsY35kRx3Rj LB7Vjt879JjmZ9FQ LBxXjVsXTQF79pkX LBpz4pF2R9W4SDhl LBHL8mppR0NXqHX8 LBkLMFwB59L5S6cq LBXd5HRx0N4z8nT0 LBLrtPdxwf8vLcSw
- BF pont 30/30 OK
bf chapelle ids: LBZ3Yc29dDKKLZ6J LBzVfKXPvFSH2ZPJ LB4dgF62vrSYQ1xx LBczv7yMZHmbndjt LBLck8kbw2qnHg5H LBk0S90HYPp1LnCV LBBxSqNzHtsWbXj5 LBwMZ4zTFKXQKhB8 LBfgrFF2JqMbFsH1 LBfgbsv5VJ0nshKG LBNPvrgTnKnlnJjP LBf22HbGyYhQZDQ4
- BF chapelle 30/30 OK
bf glaciere ids: LBq1rWPpVnzGrzMc LB82wMtrXk13xKNS LBrfWGnsXxSl4vhM LBNk9h9HsfdfwNfs LBK7T55B41bBzFn5 LBGkmZy6frzXzbPY LBdSF7J4pzbw3KBx LB8324q7j5QTS9MH LBMd2Q8LFWsCcy5D LBZfP8HXQZqSQScJ LBPqLGgWvqQ53H63 LB7BpG2l4hGXXXy3
- BF glaciere 30/30 OK
bf pavillon ids: LBwG8w44v7QQgCC7 LBrsq5DHby1Km8yL LBmZty0b8NYPCd8w LB1N4GqWq5fcsj7J LBRFp178Wgrtzczh LBpDrtxSBT2Vyk30 LBxdg20dSNLsHSlc LBZhQGN2gxCNMj2L LBvkr00ggnrtxNMN LBVhzQ58TJbHVmfk LBlqsS3jZgkWPT5G LBC4Z1z8JMsGcjB5 LBlmcPMStvX5W737 LBgGckCnB88Vv9qS LBmHwzCQZd2NphqH LB73HmfLH13qySLY LBG02HXnwTbNYhbj LBfcsp75Dgtm3XKZ LBdrKJwz0tpd88bV LB3Q63N9WxTgDN3c
- BF pavillon 30/30 OK
bf domestiques ids: LB1NDz7KphdPBG0D LBQn3D9pnxbWMw4C LB69CwwR8LhLj6R0 LBkQsyvrWT8nX9Kh LBmdGyK3GbDbV8Bf LBNM1p7wwpZcM3hK LBrW0CNV0rZP035d LBSdQw0R8Zdz24Gl LBCrqB6wj4y5wfcK LBPv2HcHLYwdmGg1 LBYshW1Qbnk56THJ LBQvZqlCJ7k9NBbH LBXWfCqkKRx7vNMX LBfLKJtnmCjC7VLf
- BF domestiques 30/30 OK
bf verger ids: LB0JyHMn3F2Bps8h LBPRqPR9BrSdgYw4 LByMRx8N7cbQTb0S LBWK703DRJGcyS3g LBNwf0mfmw0DW0Cb LBP2WrhsHG3pbdnx LB7hLpv8WLkfNKw9 LBxR8YVNg4RLhHJh LBnjSsfgLgVT3zBS LBsXYQX0kd81S3cc LBMJyVfGXDbtpxjD LBtrhxfLw3lwgt8g LBCGgfb22Y0w8QpB LB0Pz2t17XS29VXj
- BF verger 30/30 OK
- TERMINÉ : 16/16 décors à 30 objets. Aucune IA Canva supplémentaire pour le complément (56 ops IA au total).

== AGRANDISSEMENT échelle salle à manger (demande 09/12 21:26) == scale.py <room> -> /tmp/ops_<room>.json ; read (open_transaction, filter element_ids 1 id) -> edit keep_open -> commit
- SCALE boudoir OK
- SCALE office OK
- SCALE orangerie OK
- SCALE ecuries OK
- SCALE garage OK
- SCALE pont OK (reste: chapelle glaciere pavillon domestiques verger labyrinthe abbaye pigeonnier fumoir[ids 1re passe à lire])
- SCALE chapelle OK
- SCALE glaciere OK
- SCALE pavillon OK
- SCALE domestiques OK
- SCALE verger OK (reste: labyrinthe abbaye pigeonnier fumoir)
- SCALE labyrinthe OK
- SCALE abbaye OK
- SCALE pigeonnier OK
fumoir ids: LBY3x0ZPzPKwdcDj LB3xB9sZXZcNZXR9 LBgMJtBVZ9MLc3bc LBk7yYwrW4LCD9CQ LBTPGcmhs0TtwsGS LBw4qC72J7MpMFF7 LBxL399g0XyyS3kH LB1r7wC2zmcgtrrd LBRpjYlMyNqjKnmr LBwNKV1lKdtx1MyR LBCY4rmjjkVKSk5p LB6zTK6GKHVzW7Y7 LBp2zf7ySzYh6KrQ LBs27Gq9Kf6gjbtz LByTcct3R964zDZ2 LB68wMnH7sRg1LbW
- SCALE fumoir OK — 15/15 décors agrandis
- FUMOIR VALIDÉ par Xavier (09/12 23:02) : état final dans fumoir_final.json [nom,L,T,W,H,rot,opacité]. Ne plus toucher au fumoir. Excel v3.
- BOUDOIR VALIDÉ par Xavier (10/12 21:56) : boudoir_final.json. Ne plus toucher. Excel v4.
- Office : 'Une bouteille de soda' renommée 'Un flacon vaporisateur' (EN: 'An atomizer bottle') à la demande de Xavier 12/12. Le texte alternatif Canva (LBLdXvTvDZyW3FWW) dit encore 'Une bouteille de soda' : mapper ce nom lors du relevé final.
- OFFICE VALIDÉ par Xavier (12/12 23:07) : office_final.json. Ne plus toucher. Excel v6.
- Office : bouchon de liège agrandi par Xavier (28x23), office_final.json mis à jour, Excel v7.
- ORANGERIE VALIDÉE par Xavier (13/12 14:30) : orangerie_final.json. Ne plus toucher. Excel v8.
- ÉCURIES VALIDÉES par Xavier (13/12 21:33) : ecuries_final.json. Ne plus toucher. Excel v9.
- GARAGE VALIDÉ par Xavier (13/12 22:23) : garage_final.json. Ne plus toucher. Excel v10.
- VIEUX PONT VALIDÉ par Xavier (15/12 21:41) : pont_final.json. Ne plus toucher. Excel v11. NB: outil Canva désormais edit-design-v2 (cancel/commit identiques).
- CHAPELLE ET CAVEAU VALIDÉS par Xavier (16/12 15:15) : chapelle_final.json. Ne plus toucher. Excel v12.
- GLACIÈRE VALIDÉE par Xavier (16/12 15:32) : glaciere_final.json. Ne plus toucher. Excel v13.
- PAVILLON DE CHASSE VALIDÉ par Xavier (16/12 17:13) : pavillon_final.json. Ne plus toucher. Excel v14.
- QUARTIERS DES DOMESTIQUES VALIDÉS par Xavier (17/12 14:40) : domestiques_final.json. Ne plus toucher. Excel v15. Restent : verger, labyrinthe, abbaye, pigeonnier.
- VERGER VALIDÉ par Xavier (17/12 14:52) : verger_final.json. Ne plus toucher. Excel v16. Restent : labyrinthe, abbaye, pigeonnier.
- LABYRINTHE VALIDÉ par Xavier (17/12 15:06) : labyrinthe_final.json. Ne plus toucher. Excel v17. Restent : abbaye, pigeonnier.
- ABBAYE VALIDÉE par Xavier (17/12 16:07) : abbaye_final.json. Ne plus toucher. Excel v18. Reste : pigeonnier.
- PIGEONNIER VALIDÉ (17/12 17:26) : pigeonnier_final.json. 15/15 DÉCORS VALIDÉS. Excel v19.

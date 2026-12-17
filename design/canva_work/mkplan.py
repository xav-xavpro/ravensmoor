import json
S={}
def s(k,items): S[k]=[i.split('|') for i in items]
s("S1",["salle|Un verre à vin en cristal|a crystal wine glass","salle|Un porte-toasts en argent|a silver toast rack","salle|Une serviette de lin pliée|a folded white linen napkin","salle|Un poivrier en argent|a silver pepper pot",
"salle|Un petit pain|a bread roll","salle|Une pelle à tarte|a silver cake server","salle|Une grappe de raisin|a bunch of purple grapes","salle|Un rince-doigts|a small silver finger bowl",
"boudoir|Une épingle à chapeau|a long hat pin with a pearl head","boudoir|Un nœud de ruban de soie|a pink silk ribbon bow","boudoir|Un tube de rouge à lèvres|an art deco lipstick tube","boudoir|Un mouchoir de dentelle|a white lace handkerchief",
"boudoir|Une paire de boucles d'oreilles|a pair of drop earrings","boudoir|Un peigne à cheveux|a tortoiseshell hair comb","boudoir|Un vaporisateur de parfum|a perfume atomizer with a bulb","boudoir|Un polissoir à ongles|a silver nail buffer"])
s("S2",["fumoir|Un cigare|a single cigar","fumoir|Un briquet en argent|a silver cigarette lighter","fumoir|Un crachoir en laiton|a brass spittoon","fumoir|Une paire de dés|a pair of ivory dice",
"fumoir|Un stylo-plume|a black fountain pen","fumoir|Un nœud papillon|a black bow tie","fumoir|Une blague à tabac|a leather tobacco pouch","fumoir|Une loupe|a magnifying glass",
"fumoir|Une planche de cribbage|a wooden cribbage board","fumoir|Un portefeuille de cuir|a brown leather wallet","fumoir|Un as de pique|a single ace of spades playing card","fumoir|Une pile de pièces d'or|a small stack of gold coins",
"fumoir|Un haut-de-forme|a black silk top hat","pavillon|Une corne à poudre|a powder horn","pavillon|Un appelant en bois|a wooden duck decoy","pavillon|Un collet à lapin|a wire rabbit snare"])
s("S3",["office|Un éteignoir|a brass candle snuffer","office|Une brosse à miettes|a crumb brush and tray","office|Une boîte à biscuits|a decorated biscuit tin","office|Un bocal de cornichons|a glass jar of pickles",
"office|Des poids de balance|a set of brass scale weights","office|Un fouet|a wire whisk","office|Un bouchon de liège|a wine cork","office|Une pelote de ficelle|a ball of kitchen string",
"office|Une fourchette à griller|a long toasting fork","office|Un flacon vaporisateur|a glass soda bottle","office|Une cuillère en bois|a wooden spoon","office|Une pile d'assiettes|a small stack of dinner plates",
"office|Une étiquette de clé|a brass key tag","domestiques|Un œuf à repriser|a wooden darning egg","domestiques|Un dé à coudre|a silver thimble","domestiques|Une paire de ciseaux|a pair of sewing scissors"])
s("S4",["orangerie|Une orange|an orange","orangerie|Un ananas|a pineapple","orangerie|Un sachet de graines|a small paper seed packet without text","orangerie|Une griffe de jardin|a small hand fork",
"orangerie|Un plantoir|a wooden dibber","orangerie|Un vase de verre|a glass flower vase","orangerie|Un coussin d'agenouillement|a garden kneeling pad","orangerie|Une petite fougère en pot|a small potted fern",
"orangerie|Un presse-citron|a glass lemon squeezer","orangerie|Une suspension fleurie|a hanging flower basket","orangerie|Une botte de tuteurs|a bundle of bamboo canes","orangerie|Un pot de géranium|a pot of red geraniums",
"verger|Un panier trug|a wooden garden trug","verger|Une petite caisse à pommes|a small wooden apple crate","verger|Une pomme rouge|a red apple","verger|Une paire de bottes de jardin|a pair of rubber garden boots"])
s("S5",["ecuries|Un cure-pied|a hoof pick","ecuries|Une boîte de savon glycériné|a round tin of saddle soap","ecuries|Une carotte|a carrot","ecuries|Une cocarde de concours|a red prize rosette",
"ecuries|Un mors|a horse bridle bit","ecuries|Un étrier|a steel stirrup","ecuries|Une pelle à grain|a metal feed scoop","ecuries|Un marteau de maréchal-ferrant|a farrier's hammer",
"ecuries|Un peigne à crinière|a metal mane comb","ecuries|Un filet à foin|a hay net","ecuries|Une casquette de jockey|a striped jockey cap","ecuries|Une petite coupe trophée|a small silver trophy cup",
"ecuries|Une brosse douce|a horse body brush","ecuries|Une boîte de sucres|a small box of sugar cubes","pavillon|Une plume de faisan|a long pheasant tail feather","pavillon|Un bois de cerf|a shed deer antler"])
s("S6",["garage|Une bougie d'allumage|a spark plug","garage|Un manomètre de pneu|a tyre pressure gauge","garage|Une pince|a pair of pliers","garage|Un marteau|a hammer",
"garage|Un cadenas|a brass padlock","garage|Une sonnette de vélo|a bicycle bell","garage|Une clé de voiture|an old car key","garage|Un enjoliveur|a chrome hubcap",
"garage|Une pompe à graisse|a grease gun","garage|Une mascotte de capot|a winged car bonnet mascot","garage|Une boîte de graisse|a tin of grease","garage|Une bobine de fil|a coil of copper wire",
"garage|Un maillet en bois|a wooden mallet","pont|Un bouchon de pêche|a red and white fishing float","pont|Un moulinet|a brass fishing reel","pont|Un canard|a mallard duck"])
s("S7",["pont|Un martin-pêcheur|a kingfisher","pont|Un nénuphar|a water lily","pont|Une nasse à anguilles|a wicker eel trap","pont|Une rame|a wooden oar",
"pont|Une casquette|a flat cap","pont|Un filet de pêche|a fishing net","pont|Un seau en fer-blanc|a tin bucket","pont|Un canard en bois|a wooden toy duck",
"pont|Une botte de roseaux|a bundle of reeds","pont|Un journal détrempé|a soggy folded newspaper","pont|Un porte-monnaie|a small leather coin purse","chapelle|Un lumignon|a votive candle in red glass",
"chapelle|Un plateau de quête|a brass collection plate","chapelle|Une image pieuse|a small holy card without text","chapelle|Une urne de pierre|a small stone funeral urn","chapelle|Une alliance|a gold wedding ring"])
s("S8",["chapelle|Une voilette de deuil|a black lace mourning veil","chapelle|Un bouquet de violettes|a small bunch of violets","chapelle|Une paire de gants noirs|a pair of black gloves","chapelle|Une boîte à encens|a brass incense box",
"chapelle|Une clochette d'autel|a brass altar bell","chapelle|Un missel noir|a small black prayer book","chapelle|Une colombe de pierre|a small stone dove","glaciere|Un homard|a red lobster",
"glaciere|Une meule de fromage|a wheel of cheese","glaciere|Un panier d'œufs|a basket of eggs","glaciere|Une motte de beurre|a block of butter","glaciere|Un jambon|a ham",
"glaciere|Une truite|a trout","glaciere|Une bouteille de lait|a glass milk bottle","glaciere|Une paire de moufles|a pair of wool mittens","glaciere|Un couperet|a meat cleaver"])
s("S9",["glaciere|Une cuillère à glace|an ice cream scoop","glaciere|Un pâté en croûte|a game pie","glaciere|Un canard plumé|a plucked duck","pavillon|Un quart en fer-blanc|a tin mug",
"pavillon|Une poêle|a cast iron frying pan","pavillon|Une pipe|a briar pipe","pavillon|Une pierre à aiguiser|a whetstone","pavillon|Une baguette de nettoyage|a gun cleaning rod",
"pavillon|Un collier de chien|a leather dog collar","pavillon|Une gamelle de chien|a dog bowl","pavillon|Une paire de gants de cuir|a pair of leather gloves","pavillon|Une écharpe écossaise|a tartan scarf",
"pavillon|Une bécasse|a woodcock bird","pavillon|Une miche de pain|a loaf of bread","pavillon|Une boîte de thé|a tin of tea","pavillon|Un jeu de cartes|a deck of playing cards"])
s("S10",["domestiques|Un savon|a bar of soap","domestiques|Une serviette pliée|a folded towel","domestiques|Une paire de pantoufles|a pair of slippers","domestiques|Un sac de pinces à linge|a bag of wooden clothes pegs",
"domestiques|Un soldat de plomb|a toy tin soldier","domestiques|Un harmonica|a harmonica","domestiques|Une assiette en fer-blanc|a tin plate","domestiques|Une boîte à boutons|a tin of buttons",
"domestiques|Une brosse à cheveux en bois|a wooden hairbrush","domestiques|Un petit miroir fêlé|a small cracked wall mirror","domestiques|Un réveil cassé|a broken small mantel clock","verger|Une prune|a purple plum",
"verger|Des cerises|a pair of cherries","verger|Une noix|a walnut","verger|Un bourdon|a bumblebee","verger|Une taupe|a mole"])
json.dump(S,open('backfill_plan.json','w'),ensure_ascii=False,indent=0)
for k,v in S.items():
  rows=[", ".join(x[2] for x in v[r*4:r*4+4]) for r in range(4)]
  open(f'prompt_{k}.txt','w').write("Sprite sheet of 16 separate isolated objects arranged in a neat 4x4 grid on a plain flat light grey background, wide empty space between each object, objects never touching or overlapping, no shadows, no text labels. Realistic oil-painting style matching a 1920s English country manor, warm natural light. "+" ".join(f"Row {i+1}: {r}." for i,r in enumerate(rows)))
print(open('prompt_S1.txt').read())

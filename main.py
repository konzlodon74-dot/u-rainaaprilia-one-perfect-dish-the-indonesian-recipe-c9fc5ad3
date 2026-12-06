import os

RECIPE = """RENDANG DAGING SAPI PADANG
The slow-cooked crown jewel of Minangkabau cooking — beef braised for hours in coconut milk and a dozen spices until the sauce turns dark, dry, and intensely savory. This is the version home cooks in West Sumatra actually make: no shortcuts, just patience and a heavy pot.

Serves: 6-8 people
Total time: about 3 hours (mostly hands-off, last 45 minutes need attention)
Heat: medium at first, then low — never a rolling boil after step 2

INGREDIENTS

For the beef and coconut milk:
- 1 kg beef chuck or brisket, cut into 4-5 cm cubes (about 16 pieces)
- 1.5 litres thick coconut milk (from 3 coconuts, or 3 x 400 ml cans plus 300 ml water)
- 2 stalks lemongrass, white part only, bruised and tied in a knot
- 4 kaffir lime leaves, torn in half, stems removed
- 2 turmeric leaves, tied in a knot (skip if unavailable)
- 1 cinnamon stick, about 5 cm
- 3 star anise
- 5 cloves
- 2 tablespoons tamarind water (1 teaspoon tamarind paste dissolved in 2 tablespoons warm water)
- 1.5 teaspoons fine salt, plus more to taste
- 1 teaspoon granulated sugar

For the spice paste (bumbu halus):
- 200 g shallots, peeled (about 15 medium)
- 8 cloves garlic
- 150 g curly red chilies, deseeded for medium heat (about 12 chilies)
- 4 cm fresh ginger, peeled
- 5 cm fresh galangal, peeled and sliced thin
- 4 cm fresh turmeric, peeled (or 1 teaspoon turmeric powder)
- 1 teaspoon coriander seeds, toasted
- 1/2 teaspoon cumin seeds, toasted
- 1/2 teaspoon black peppercorns
- 4 candlenuts, toasted (or macadamia nuts)
- 3 tablespoons neutral cooking oil, for blending

METHOD

1. Make the paste (15 minutes).
   Blend all the bumbu halus ingredients with the oil into a smooth paste. If the blender struggles, add 2-3 tablespoons of the coconut milk. It should look like a thick, brick-red puree and smell sharply fragrant.

2. Start the braise (10 minutes).
   Put the beef, spice paste, coconut milk, lemongrass, lime leaves, turmeric leaves, cinnamon, star anise, and cloves into a large heavy pot or wok. Stir well. Bring to a gentle boil over medium heat, stirring constantly for the first 10 minutes so the coconut milk does not split. Skim off any foam.

3. Simmer and reduce (about 1 hour 30 minutes).
   Lower the heat to medium-low so the surface barely simmers. Cook uncovered, stirring every 10-15 minutes and scraping the bottom. The sauce will go from soupy and pale to thick and golden. The beef should be tender but still holding its shape. If it sticks, lower the heat and stir more often.

4. The rendang stage — kalio to rendang (45-60 minutes).
   Keep cooking on low heat. The oil will separate and the sauce will darken to a deep brown. Stir almost constantly now, folding the beef gently so the pieces do not break. Add the tamarind water, salt, and sugar. Taste: it should be savory first, then warm with chili, with a faint sour lift at the end. Adjust salt now, not later.

5. Finish dry (10 minutes).
   Cook until the sauce is almost completely absorbed and the beef is coated in a dark, oily spice crust. The pieces should look glossy and slightly caramelised at the edges. Remove the lemongrass, leaves, cinnamon, star anise, and cloves.

SERVING

Rest the rendang for 20 minutes before serving; it tastes even better the next day. Serve with steaming white rice, a simple cucumber and tomato salad, and sambal hijau if you like extra heat. Rendang keeps for 5 days in the fridge and freezes beautifully for up to 3 months.

TIPS FOR SUCCESS

- Do not rush step 4. Real rendang is defined by the dry, dark finish — if it is still saucy, it is kalio, not rendang.
- Use a wide, heavy pan so the liquid reduces evenly and the bottom caramelises instead of burning.
- If using canned coconut milk, choose full-fat and shake the cans well before opening.
"""

def main():
    output_path = "/output/entry.txt"
    parent_dir = os.path.dirname(output_path)
    if parent_dir:
        os.makedirs(parent_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()

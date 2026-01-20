#!/usr/bin/env python3

import re

# Read the file
with open('/workspace/product.php', 'r') as f:
    content = f.read()

# Define the old and new blocks
old_block = '''                        <?php if ($product['product_type'] === 'unstitched' && isset($product['price_per_meter'])): ?>
                            ₹<?php echo number_format($product['price_per_meter'], 2); ?>
                            <span class="price-unit">/ meter</span>

                            <?php if ($product['stitch_charges'] > 0): ?>
                                <div class="stitching-info" style="margin-top: 0.25rem;">
                                    <i class="fas fa-scissors" style="color: var(--primary);"></i>
                                    Stitching available: + ₹<?php echo number_format($product['stitch_charges'], 2); ?>
                                </div>
                            <?php endif; ?>

                            <div id="totalPriceContainer" style="font-size: 1.2rem; margin-top: 0.5rem;">
                                Total: ₹<span id="calculatedPrice"><?php echo number_format($product['price_per_meter'], 2); ?></span>
                            </div>
                        <?php else: ?>
                            ₹<?php echo number_format($product['price'], 2); ?>
                        <?php endif; ?>'''

new_block = '''                        <?php if ($product['product_type'] === 'unstitched'): ?>
                            <?php if ($product['price_type'] === 'per_meter' && isset($product['price_per_meter'])): ?>
                                ₹<?php echo number_format($product['price_per_meter'], 2); ?>
                                <span class="price-unit">/ meter</span>

                                <?php if ($product['stitch_charges'] > 0): ?>
                                    <div class="stitching-info" style="margin-top: 0.25rem;">
                                        <i class="fas fa-scissors" style="color: var(--primary);"></i>
                                        Stitching available: + ₹<?php echo number_format($product['stitch_charges'], 2); ?>
                                    </div>
                                <?php endif; ?>

                                <div id="totalPriceContainer" style="font-size: 1.2rem; margin-top: 0.5rem;">
                                    Total: ₹<span id="calculatedPrice"><?php echo number_format($product['price_per_meter'], 2); ?></span>
                                </div>
                            <?php elseif ($product['price_type'] === 'total'): ?>
                                ₹<?php echo number_format($product['price'], 2); ?>
                                <?php if ($product['stitch_charges'] > 0): ?>
                                    <div class="stitching-info" style="margin-top: 0.25rem;">
                                        <i class="fas fa-scissors" style="color: var(--primary);"></i>
                                        Stitching available: + ₹<?php echo number_format($product['stitch_charges'], 2); ?>
                                    </div>
                                <?php endif; ?>
                            <?php else: ?>
                                ₹<?php echo number_format($product['price'], 2); ?>
                            <?php endif; ?>
                        <?php else: ?>
                            ₹<?php echo number_format($product['price'], 2); ?>
                        <?php endif; ?>'''

# Replace the block
new_content = content.replace(old_block, new_block)

# Write the modified content back to the file
with open('/workspace/product.php', 'w') as f:
    f.write(new_content)

print("Successfully updated product.php")
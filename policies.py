# policies.py
# ShopMart synthetic policy knowledge base
# Expanded to realistic length for proper RAG chunking
# Each doc is ~400-600 words to get 8-12 chunks per document

POLICIES = [
    {
        "title": "Returns and Refunds Policy",
        "url": "https://shopmart.example.com/policies/returns",
        "content": """
SHOPMART RETURNS AND REFUNDS POLICY
Last Updated: January 2026

Section 1: Standard Return Window
Customers may return most items within 30 days of delivery for a full refund. Items must be unused, in original packaging, and in resalable condition. The original tags must be attached and the product must not show signs of use or wear. Proof of purchase is required for all returns, either in the form of an order confirmation email or a physical receipt. Returns initiated after 30 days will not be accepted under any circumstances, regardless of the condition of the item or the reason for the return request.

Section 2: Refund Processing
Refunds are processed within 5-7 business days after the returned item is received and inspected at our warehouse. Refunds are issued exclusively to the original payment method used at the time of purchase. We are unable to issue refunds to a different card, bank account, or payment method than the one originally used. Shipping costs are non-refundable unless the return is due to a ShopMart error such as wrong item shipped or item damaged in transit. Customers should expect to see the refund reflected in their account within 3-5 business days after we process it, depending on their bank or payment provider.

Section 3: Final Sale Items
Items marked as Final Sale at the time of purchase are strictly non-returnable and non-refundable. This includes all clearance items, seasonal sale items explicitly marked as final sale, and any customized or personalized products. No exceptions will be made for Final Sale items regardless of the reason for the return request, including defect claims, unless the item arrives in a condition that is clearly unusable or significantly different from the product listing description. Customers who believe a Final Sale item is genuinely defective should contact support with photographic evidence for a case-by-case review by our director team.

Section 4: Opened Items
Opened items may be returned within 30 days only if the item is defective or damaged upon arrival, or if the wrong item was delivered. Opened items returned for reasons other than defect or wrong delivery are subject to a 15% restocking fee deducted from the refund amount. Items that have been used, washed, assembled, or modified in any way are not eligible for return unless defective. Customers are advised to inspect items carefully before opening or using them.

Section 5: Digital Products and Software
Digital products including software licenses, ebooks, streaming access codes, and downloadable content are non-refundable once the product has been accessed or downloaded. A full refund may be issued within 24 hours of purchase if the digital product has not yet been accessed. Customers who experience technical issues with digital products should contact our support team for troubleshooting before requesting a refund. We reserve the right to verify whether a digital product has been accessed before approving any refund request.

Section 6: Return Shipping
For defective items or items that were incorrectly shipped by ShopMart, we provide a prepaid return shipping label via email within 24 hours of the approved return request. For all other returns, the customer is responsible for return shipping costs. We strongly recommend using a trackable shipping method for all returns, as ShopMart is not responsible for returned items that are lost in transit. Items must be securely packaged for return shipping. ShopMart reserves the right to deny a refund if an item is damaged during return transit due to improper packaging.

Section 7: In-Store Returns
Items purchased online may be returned to any ShopMart physical store location within the standard 30-day window. In-store returns are processed immediately and refunds are issued to the original payment method. Store credit may be offered as an alternative for customers who prefer instant resolution without waiting for bank processing times.
"""
    },
    {
        "title": "Hygiene and Perishable Items Policy",
        "url": "https://shopmart.example.com/policies/hygiene-perishable",
        "content": """
SHOPMART HYGIENE AND PERISHABLE ITEMS POLICY
Last Updated: January 2026

Section 1: Non-Returnable Hygiene Items
The following items cannot be returned once opened due to health and safety regulations enforced by ShopMart and required by applicable consumer health laws. Personal care products including shampoo, conditioner, body wash, skincare products, facial creams, and cosmetics cannot be returned once the seal is broken. Undergarments, swimwear, and intimate apparel cannot be returned for hygiene reasons regardless of whether they have been used. Earrings, nose rings, and all body jewelry cannot be returned once removed from original packaging due to health and piercing safety concerns. Medical devices including thermometers, blood pressure monitors, glucose meters, and health monitors are non-returnable once opened. Toothbrushes, electric shavers, hair clippers, and oral care products of any kind cannot be returned once the packaging seal is broken.

Section 2: Perishable Food and Beverage Items
Perishable items including fresh food, beverages, flowers, live plants, and consumable goods are subject to special return and refund policies distinct from our standard return policy. Perishable items may only be returned or refunded if they arrive in a damaged condition, are visibly spoiled upon delivery, or are a completely incorrect item. Claims for damaged or spoiled perishable items must be made within 48 hours of the confirmed delivery time, as we cannot assess spoilage claims made after this window. Clear photographic evidence of the damaged or spoiled condition is required for all perishable item claims. Refunds for eligible perishable item claims are issued as store credit or product replacement by default. Cash refunds for perishable items are available only when the item arrived in a condition that was clearly unacceptable due to a ShopMart packing or shipping error.

Section 3: Temperature-Sensitive and Refrigerated Items
Items that require refrigeration or specific temperature control during shipping, such as certain supplements, specialty foods, or temperature-sensitive health products, are eligible for a full refund or replacement only if they arrive in an unacceptable condition caused by a shipping failure. Customers must report temperature-sensitive item quality issues within 24 hours of delivery, as we cannot process claims after this period for these product categories. ShopMart uses specialized packaging and temperature-controlled shipping for applicable items, and claims must demonstrate that our packaging failed rather than that the product was left unrefrigerated by the customer after delivery.

Section 4: Food Safety Regulations
ShopMart does not accept physical returns of any food items for food safety and regulatory compliance reasons. If a food item you received is defective, contaminated, mislabeled, or incorrect, a replacement shipment or store credit will be issued after our team verifies the claim. In cases of potential contamination, ShopMart may request that the customer dispose of the item rather than return it, and we will issue a full refund. Customers who have consumed a food item and experienced an adverse reaction should contact our safety team immediately and seek medical attention. ShopMart takes food safety claims extremely seriously and investigates all such reports.

Section 5: Flowers and Live Plants
Fresh flowers and live plants are inherently perishable and their condition depends on proper care after delivery. ShopMart guarantees that flowers and plants will be in fresh condition upon delivery. Claims for flowers or plants that appear wilted, damaged, or in poor condition must be submitted within 24 hours of delivery with photographs. Normal wilting that occurs after 48 hours of delivery is not eligible for a refund, as post-delivery care is the customer responsibility. Replacement or store credit will be offered for eligible claims at the discretion of our support team.
"""
    },
    {
        "title": "Cancellation Policy",
        "url": "https://shopmart.example.com/policies/cancellations",
        "content": """
SHOPMART ORDER CANCELLATION POLICY
Last Updated: January 2026

Section 1: One-Hour Cancellation Window
Orders may be cancelled within one hour of placement at absolutely no charge and with a full refund to the original payment method. This one-hour window exists because our warehouse begins processing orders very quickly after placement to ensure fast dispatch times. After one hour has passed, cancellation is not guaranteed as orders may have already entered our warehouse processing queue. Customers wishing to cancel should do so immediately through their account order page or by contacting support, as waiting even a few minutes may result in an order that can no longer be cancelled.

Section 2: Orders in Processing Status
Once an order enters processing status in our warehouse system, cancellation requests will be evaluated on a case-by-case basis by our warehouse team. Approximately 30 percent of cancellation requests made during processing are successful, depending on where in the processing stage the order is. If cancellation is not possible because the order has already been picked and packed, customers may refuse delivery when the carrier attempts delivery and initiate a return. A restocking fee of up to 10 percent may apply for orders that are successfully cancelled after processing has begun, to cover warehouse handling costs already incurred.

Section 3: Cancellation of Shipped Orders
Orders that have already shipped and received a tracking number cannot be cancelled under any circumstances. Customers must wait for the delivery to be completed or refused and then initiate a standard return following our Returns and Refunds Policy. Return shipping costs will apply as outlined in the Returns Policy for non-defective items. Customers who refuse delivery will have their refund processed after the item is returned to our warehouse, which typically takes 5-10 business days depending on the carrier.

Section 4: Subscription Order Cancellations
Subscription orders including meal kits, recurring deliveries, and membership boxes must be cancelled at least 48 hours before the next scheduled billing and shipment date. Cancelling a subscription stops future charges and shipments but does not automatically trigger a refund for the current billing period if the order has already been processed. Customers who cancel a subscription within 48 hours of billing may contact support to request a refund for the most recent charge, which will be considered on a case-by-case basis.

Section 5: Pre-Order Cancellations
Pre-orders for items not yet available may be cancelled at any time before the item ships, with a full refund issued to the original payment method within 3-5 business days. Once a pre-order item ships, the order enters standard shipment status and standard cancellation and return policies apply. Customers with pre-orders will receive an email notification 48 hours before shipment begins as a reminder to cancel if they no longer wish to receive the item.

Section 6: Custom and Special Orders
Custom orders, personalized items, and special orders placed through our custom order portal cannot be cancelled once production has begun, as these items are manufactured specifically for the individual customer. Customers placing custom orders acknowledge at checkout that the order is non-cancellable and non-refundable once confirmed. Exceptions may be made if a production error occurs on our side that results in a product significantly different from what was ordered.
"""
    },
    {
        "title": "Shipping and Delivery Policy",
        "url": "https://shopmart.example.com/policies/shipping",
        "content": """
SHOPMART SHIPPING AND DELIVERY POLICY
Last Updated: January 2026

Section 1: Domestic Shipping Timeframes
Standard shipping within India takes 5-7 business days from the date of dispatch. Express shipping is available for most products and delivers within 2-3 business days. Overnight shipping is available for eligible items when the order is placed before 12 PM local time on a business day. Orders placed after 12 PM for overnight delivery will ship the next business day. Shipping timeframes are estimates and may vary during peak seasons, national holidays, or due to carrier delays. ShopMart dispatches orders within 1-2 business days of order placement for in-stock items.

Section 2: International Shipping Timeframes
International shipping takes 10-21 business days depending on the destination country and selected shipping method. International express shipping is available to select countries and delivers within 5-10 business days. International overnight shipping is not available for any destination outside the domestic market. All international shipments are subject to customs clearance in the destination country, which may add additional time beyond the estimated delivery window. ShopMart is not responsible for delays caused by customs inspection or clearance processes.

Section 3: Lost Package Definition and Claims
A domestic package shipped via standard shipping is considered potentially lost if it has shown no tracking movement for 10 consecutive business days. A domestic express package is considered potentially lost after 5 business days of no tracking movement. International packages are considered potentially lost after 30 business days of no tracking movement. Customers must file a lost package claim through the ShopMart Help Center within 60 days of the original order date, as claims filed after this period cannot be processed. ShopMart will initiate a carrier investigation upon receiving a lost package claim.

Section 4: Shipping Delays
Shipping delays caused by carrier operational issues, extreme weather conditions, natural disasters, or customs inspections are not eligible for a refund of shipping costs, as these events are outside ShopMart's control. Delays caused directly by ShopMart errors such as incorrect shipping labels, late dispatch, or wrong carrier selection are eligible for a full refund of shipping costs paid. Customers experiencing significant delays are encouraged to contact support, who can initiate a carrier trace on the package.

Section 5: Delivery Attempts and Failed Deliveries
Carriers will make up to three delivery attempts for packages requiring a signature or that could not be delivered due to access issues. After three failed delivery attempts, the package will be returned to ShopMart's warehouse. Re-delivery fees may apply for packages that need to be reshipped due to failed delivery attempts caused by the customer being unavailable or an incorrect address. Customers are responsible for ensuring that the delivery address provided at checkout is accurate and accessible.

Section 6: International Customs and Duties
International customers are solely responsible for all customs duties, import taxes, and fees charged by the destination country's customs authority. ShopMart declares the accurate value and content of all international shipments as required by law and cannot mark packages as gifts or undervalue them to reduce customs liability. Customers who refuse to pay customs duties and cause a package to be returned will be refunded for the product cost only, minus the original shipping fee and any return shipping costs incurred by ShopMart.
"""
    },
    {
        "title": "Lost Package Claims Policy",
        "url": "https://shopmart.example.com/policies/lost-packages",
        "content": """
SHOPMART LOST PACKAGE CLAIMS POLICY
Last Updated: January 2026

Section 1: Eligibility Criteria for Lost Package Claims
Lost package claims are eligible for investigation when tracking shows no movement for 5 or more consecutive business days for domestic shipments, or 15 or more consecutive business days for international shipments. Claims are also eligible when tracking shows a delivered status but the customer genuinely did not receive the package. Customers must file claims within 60 days of the original order date. Claims filed outside this window will not be processed.

Section 2: Delivered But Not Received Claims
When tracking shows a package as delivered but the customer reports non-receipt, customers must first check with neighbors, building security, and other household members before filing a claim, as carriers sometimes leave packages with nearby individuals or in secure locations. Customers should also check their building's mailroom or package locker if applicable. For packages valued over $100 where delivery cannot be confirmed, ShopMart may require a police report before issuing a refund or replacement. ShopMart will conduct a carrier investigation for all delivered-but-not-received claims, which typically takes 3-7 business days. ShopMart reserves the right to deny claims where the delivery address provided was incorrect or incomplete.

Section 3: Carrier Investigation Process
Upon receiving a valid lost package claim, ShopMart initiates a formal investigation with the shipping carrier within one business day. Carriers are given 5-10 business days to investigate and respond. During this period, ShopMart will keep the customer informed of investigation progress. If the carrier confirms the package is lost, ShopMart will process a resolution within 2 business days of receiving carrier confirmation. If the carrier finds that the package was delivered or is still in transit, ShopMart will communicate the carrier findings to the customer.

Section 4: Resolution Options for Lost Packages
For packages confirmed as lost by carrier investigation, customers may choose between a full refund to the original payment method or a replacement shipment of the same item if it is still available in inventory. ShopMart will not offer both a refund and a replacement for the same lost package claim. For high-demand or limited inventory items, a refund may be the only available option if replacement stock is not available at the time of resolution.

Section 5: Limitations and Exclusions
Lost package claims for international shipments are subject to additional verification requirements due to the complexity of international carrier investigations. ShopMart is not liable for packages lost due to incorrect delivery addresses provided by the customer. Packages that show as delivered to the correct address and for which no theft report or neighbor confirmation can be provided may be denied after investigation. Customers with a history of multiple lost package claims may be subject to additional verification requirements.
"""
    },
    {
        "title": "Promotions and Coupon Terms",
        "url": "https://shopmart.example.com/policies/promotions",
        "content": """
SHOPMART PROMOTIONS AND COUPON TERMS
Last Updated: January 2026

Section 1: General Coupon Terms and Conditions
Coupons and promotional codes issued by ShopMart are valid for one-time use only per customer account unless the coupon is explicitly marked as multi-use. Coupons cannot be combined with other promotional offers, discount codes, or active sale prices unless the coupon terms explicitly state otherwise. All coupons have no cash value, are non-transferable between accounts, and cannot be sold or distributed without ShopMart's written permission. Expired coupons will not be honored under any circumstances, including cases where the customer claims they were unaware of the expiry date. ShopMart does not reissue expired coupons as a matter of policy.

Section 2: Discount Application Rules
Percentage-based discount coupons apply to the product subtotal before shipping charges and applicable taxes are added. Fixed amount discount coupons apply to the product subtotal and will not reduce the order total below zero. If the fixed discount amount exceeds the order subtotal, the remaining discount is forfeited and not carried over to future orders. When a discounted item is returned, the refund amount is calculated based on the actual amount paid after the coupon discount was applied, not the original item price. Customers who use a percentage coupon will receive a proportional refund reflecting the discount applied.

Section 3: Flash Sales and Limited Time Promotions
Flash sale prices are active only during the explicitly specified sale period and apply at the time of purchase completion, not at the time items are added to cart. Adding an item to your cart during a flash sale does not reserve the sale price, and the price may revert to regular pricing if the cart is abandoned and the sale ends. Flash sale items may be marked as Final Sale and therefore non-returnable. This designation will be clearly displayed on the product page and at checkout before purchase confirmation. ShopMart reserves the right to cancel flash sale orders that appear to be fraudulent or placed by bots.

Section 4: Referral Program and Loyalty Points
Referral credits earned through ShopMart's referral program expire 12 months from the date they are issued to the referring customer's account. Loyalty points accumulated through purchases expire after 18 months of account inactivity, defined as no purchases or point redemptions during that period. Loyalty points and referral credits cannot be redeemed for cash under any circumstances and cannot be applied toward gift card purchases, charitable donations, or taxes and shipping fees. Points are credited to accounts after the order return window has passed to prevent gaming of the loyalty system.

Section 5: Price Matching Policy
ShopMart offers price matching for identical items sold by authorized retail partners included on our approved price match list. Price matching is not available for items sold by marketplace sellers on ShopMart or other platforms, auction websites, clearance or liquidation sales, or items offered as part of a membership program. Price match requests must be submitted to support within 7 days of purchase with a direct link to the competitor's current listing. Price matching will not be applied retroactively to orders older than 7 days.
"""
    },
    {
        "title": "Damaged and Incorrect Item Policy",
        "url": "https://shopmart.example.com/policies/damaged-incorrect",
        "content": """
SHOPMART DAMAGED AND INCORRECT ITEM POLICY
Last Updated: January 2026

Section 1: Reporting Damaged Items
If an item arrives in a damaged condition, customers must report the damage within 7 days of the confirmed delivery date. Reports submitted after 7 days will not be eligible for damage-related refunds or replacements, as we cannot verify that damage occurred during shipping versus post-delivery handling by the customer. To file a damage claim, customers must provide clear photographs of the damaged item, the damaged packaging, and the shipping label. All original packaging including boxes, padding, and wrapping materials must be retained until the claim is fully resolved, as we may request the return of packaging for carrier insurance claims.

Section 2: Resolution for Damaged Items
ShopMart will offer a full refund to the original payment method or a free replacement shipment for all confirmed damaged items. The choice between refund and replacement is at the customer's discretion for items that are available in inventory. If the item is out of stock, a full refund will be provided. Damage caused by customer misuse, improper assembly, drops, or normal wear and tear is not covered under our damaged item policy. ShopMart may request the return of a damaged item before processing the refund or replacement, and we will provide a prepaid return label in such cases.

Section 3: Incorrect Item Delivered
If the wrong item is delivered, customers must report the error within 7 days of delivery. Photographic evidence of the incorrect item including the item itself and any labeling or packaging is required. Customers must not use, open, or modify the incorrectly delivered item, as we need to retrieve it in the condition received. ShopMart will arrange a carrier pickup of the incorrect item at no cost to the customer and ship the correct item immediately upon confirmation of the error. If the correct item is no longer available, a full refund will be issued.

Section 4: Missing Items from Orders
If items are missing from a delivered order, customers must report the missing items within 7 days of delivery. Reports must include the order number and a clear description of which specific items were not included. ShopMart will verify the reported shortage against the warehouse packing record and shipping manifest. If the shortage is confirmed, missing items will be reshipped within 2-3 business days or a partial refund will be issued for the missing items at the customer's preference.

Section 5: Packaging Damage Versus Product Damage
Damage to outer shipping packaging such as dents, tears, or crushing of the outer box does not qualify for a damaged item claim if the product inside is intact and functional. Only damage to the actual product itself that affects its use or appearance is eligible for a damage claim. If outer packaging damage has caused product damage, standard damage claim procedures apply. Customers are encouraged to inspect packages at delivery and note any visible damage with the carrier if possible.
"""
    },
    {
        "title": "Marketplace Seller Policy",
        "url": "https://shopmart.example.com/policies/marketplace",
        "content": """
SHOPMART MARKETPLACE SELLER POLICY
Last Updated: January 2026

Section 1: Identifying Marketplace Items
ShopMart sells items both directly as a first-party seller and through a marketplace of third-party sellers. Items sold by marketplace sellers are clearly identified on the product listing page with the label Sold by followed by the seller's name, which is distinct from ShopMart's own listings. Before purchasing, customers should check whether an item is sold directly by ShopMart or by a third-party marketplace seller, as the applicable policies and return procedures differ between these two selling types. First-party ShopMart items follow all standard ShopMart policies. Marketplace seller items are subject to the individual seller's policies within ShopMart's minimum standards.

Section 2: Marketplace Seller Return Policies
Each marketplace seller on ShopMart sets their own return policy, which must comply with ShopMart's minimum standards but may be more restrictive. The minimum standards require marketplace sellers to accept returns within at least 14 days for most items and to accept returns for defective or incorrectly shipped items without charging return shipping. Sellers may charge a restocking fee of up to 20 percent for non-defective returns. Customers purchasing from marketplace sellers should review the seller's individual return policy displayed on the product page before completing a purchase.

Section 3: ShopMart A-to-Z Guarantee for Marketplace Purchases
ShopMart's A-to-Z Guarantee protects customers who are unable to resolve issues directly with a marketplace seller. To invoke the A-to-Z Guarantee, customers must first contact the marketplace seller directly and allow 48 hours for the seller to respond and propose a resolution. If the seller does not respond or the proposed resolution is unsatisfactory, the customer may escalate to ShopMart's marketplace dispute team. ShopMart will investigate the dispute and may issue a refund directly from the seller's marketplace account balance for valid claims. All A-to-Z Guarantee claims must be filed within 90 days of the order date.

Section 4: Seller Performance and Account Standards
Marketplace sellers on ShopMart are subject to ongoing performance monitoring. Sellers whose average customer rating falls below 3.5 stars or whose defect rate exceeds ShopMart's thresholds are placed under performance review. Sellers under review may have their listings temporarily suspended until the issues are resolved. ShopMart reserves the right to permanently remove sellers who repeatedly violate return policies, shipping standards, or customer service requirements. Customers can report seller issues through the Help Center.

Section 5: Prohibited Marketplace Items
Marketplace sellers are strictly prohibited from listing counterfeit goods, recalled products, hazardous materials without proper disclosure, prescription medications, items that infringe intellectual property rights, or any items that violate local, national, or international laws. ShopMart actively monitors marketplace listings for prohibited items and will remove such listings immediately. Sellers found listing prohibited items will have their accounts suspended pending investigation and may be permanently banned from the marketplace.
"""
    },
    {
        "title": "Regional Policy Differences - India",
        "url": "https://shopmart.example.com/policies/regional/india",
        "content": """
SHOPMART INDIA REGIONAL POLICY
Last Updated: January 2026

Section 1: Return Window for Indian Customers
In India, the standard return window is 10 days from the date of delivery, which is shorter than the 30-day window available in other regions. This difference exists to align with Indian consumer protection regulations and ShopMart India's operational return logistics. Customers in India who wish to return an item must initiate the return within 10 days of delivery through the ShopMart app or website. Returns initiated after 10 days will not be accepted.

Section 2: GST and Tax Implications of Returns
All prices shown on ShopMart India include Goods and Services Tax as required by Indian tax law. When a return is processed, the GST component of the refund is handled in compliance with Indian GST regulations. In cases where a GST invoice has already been filed with the tax authorities, the refund of the GST portion may be issued as a credit note rather than a direct refund to the payment method. The product price component minus shipping will be refunded to the original payment method in all eligible cases.

Section 3: Cash on Delivery Orders
Cash on Delivery orders are widely available to Indian customers and represent a significant portion of orders. When a COD order is returned, the refund cannot be processed back to a cash payment and will instead be issued via bank transfer to a verified bank account provided by the customer, or as store credit at the customer's preference. Bank transfer refunds for COD orders are processed within 7-10 business days after the returned item is received and verified at the warehouse. Store credit is available immediately upon return confirmation.

Section 4: Consumer Rights Under Indian Law
ShopMart India fully complies with the Consumer Protection Act 2019 and all applicable Indian consumer protection regulations. Customers in India have the right to file consumer complaints with the National Consumer Disputes Redressal Commission if they believe their consumer rights have been violated. ShopMart India has appointed a grievance officer who handles consumer escalations and regulatory complaints. The grievance officer can be contacted at grievance.india@shopmart.example.com and is required to respond within 15 days as mandated by Indian law.

Section 5: State-Specific Product Restrictions in India
Certain products cannot be sold or shipped to specific Indian states due to state-level regulations and laws. Items subject to state-specific restrictions include alcohol, tobacco products, certain over-the-counter supplements, and any products regulated differently by state governments. Customers will be notified at the product listing level and during checkout if an item cannot be shipped to their state. ShopMart India actively maintains a list of state-specific restrictions and updates it regularly to ensure compliance.
"""
    },
    {
        "title": "Regional Policy Differences - European Union",
        "url": "https://shopmart.example.com/policies/regional/eu",
        "content": """
SHOPMART EUROPEAN UNION REGIONAL POLICY
Last Updated: January 2026

Section 1: EU Statutory Right of Withdrawal
Under European Union consumer protection law, specifically EU Directive 2011/83/EU on consumer rights, EU customers have a statutory 14-day right of withdrawal for all online purchases. This right allows EU customers to return any item within 14 calendar days of receiving it without providing any reason whatsoever. The 14-day period begins on the day after the customer receives physical possession of the goods. This EU right is separate from and in addition to ShopMart's standard return policy, and whichever provides greater benefit to the customer will apply.

Section 2: Exceptions to the EU 14-Day Right of Withdrawal
Several product categories are exempt from the EU 14-day right of withdrawal by law. These exemptions apply to perishable goods that deteriorate rapidly, sealed items that cannot be returned for hygiene or health protection reasons once the seal has been broken by the consumer, digital content where download or streaming has begun with the consumer's prior express consent, goods made to the consumer's personal specifications or clearly personalized, newspapers, periodicals, and magazines, and accommodation, transport, vehicle rental, or catering services for specific dates.

Section 3: VAT Treatment on EU Returns
When EU customers return eligible items, the full VAT amount paid is included in the refund as required by EU tax regulations. ShopMart processes VAT refunds simultaneously with the product refund. Customers should receive their complete refund including VAT within 14 days of ShopMart receiving the returned item. ShopMart issues a credit note for VAT purposes as required by the tax authorities in each EU member state where we operate.

Section 4: GDPR Data Protection Rights
ShopMart processes all EU customer personal data in strict compliance with the General Data Protection Regulation. EU customers have the right to access their personal data, request corrections to inaccurate data, request deletion of their data subject to legal retention requirements, and object to certain types of data processing. Data deletion requests are processed within 30 days of receipt. Customers wishing to exercise their GDPR rights should contact our data protection officer at privacy@shopmart.example.com.

Section 5: EU Online Dispute Resolution
EU customers who are unable to resolve complaints through ShopMart's standard support channels may use the European Commission's Online Dispute Resolution platform. ShopMart participates in the EU ODR process and is committed to resolving disputes through this platform within the required timeframes. The ODR platform provides an independent mediation process for e-commerce disputes between consumers and traders across EU member states. ShopMart's ODR contact email is odr@shopmart.example.com.
"""
    },
    {
        "title": "Fraud Prevention and Payment Disputes Policy",
        "url": "https://shopmart.example.com/policies/fraud-disputes",
        "content": """
SHOPMART FRAUD PREVENTION AND PAYMENT DISPUTES POLICY
Last Updated: January 2026

Section 1: Unauthorized Account Transactions
If a customer believes that an unauthorized transaction has occurred on their ShopMart account, they must report it immediately by emailing support@shopmart.example.com or calling our fraud hotline. Upon receiving an unauthorized transaction report, ShopMart will immediately place a security hold on the affected account to prevent further unauthorized activity while the investigation is conducted. The fraud investigation process takes 3-5 business days and may require identity verification documents from the customer. If fraud is confirmed following investigation, a full refund of all unauthorized charges will be issued to the original payment method.

Section 2: Chargeback Policy and Consequences
Customers who dispute a ShopMart charge directly with their bank or credit card company without first contacting ShopMart support may have their ShopMart account suspended during the chargeback investigation period. ShopMart will respond to all bank-initiated chargebacks within the timeframe required by the card network. Customers who file fraudulent chargebacks for items they legitimately received and kept will have their accounts permanently terminated and may be reported to relevant fraud prevention networks. ShopMart maintains comprehensive transaction records and will contest fraudulent chargebacks with documented evidence.

Section 3: Suspicious Order Detection and Cancellation
ShopMart's fraud detection systems automatically flag orders that display characteristics associated with fraudulent activity. These characteristics include multiple orders placed to different delivery addresses using the same payment method within a short period, orders originating from IP addresses or devices associated with known fraud activity, unusually large orders of high-value items placed by newly created accounts, and orders with inconsistencies between billing and shipping information. Customers whose legitimate orders are incorrectly flagged may appeal by contacting support and providing identity verification, after which the order will be reviewed within 24 hours.

Section 4: Return Fraud and Policy Abuse
Customers who abuse ShopMart's return policy by returning empty boxes, switching products and returning a different item, claiming non-receipt for delivered packages, or making false damage claims will have their accounts permanently banned from ShopMart. ShopMart maintains detailed records of return patterns and conducts random inspections of returned packages. Confirmed instances of return fraud will result in immediate account termination, denial of any pending refunds, and may result in legal action to recover the value of fraudulently obtained refunds.

Section 5: Gift Card and Store Credit Restrictions
Gift card purchases are non-refundable once purchased, regardless of whether they have been redeemed, to prevent their use in money laundering schemes. Store credit issued as a refund cannot be converted to cash or transferred to another account. Following a confirmed fraud incident involving an account, ShopMart may restrict the payment methods available for future transactions on that account as a risk mitigation measure. Accounts flagged for fraud patterns may require additional verification for high-value purchases.
"""
    },
    {
        "title": "Customer Support Escalation Policy",
        "url": "https://shopmart.example.com/policies/escalation",
        "content": """
SHOPMART CUSTOMER SUPPORT ESCALATION POLICY
Last Updated: January 2026

Section 1: Standard Support Resolution Timeframes
ShopMart's customer support team operates with defined resolution timeframes based on issue complexity. Tier 1 issues including standard return requests, basic refund inquiries, and shipping status questions are resolved within 24 hours. Tier 2 issues including disputes, damaged item claims, lost package investigations, and marketplace escalations are resolved within 3-5 business days. Tier 3 issues including legal matters, large value claims above $500, regulatory complaints, and suspected fraud investigations are resolved within 10-15 business days. These timeframes begin when a complete claim with all required documentation is submitted.

Section 2: Mandatory Escalation Triggers
Certain situations require mandatory escalation to a senior support agent or management team and cannot be resolved by a standard Tier 1 agent. These mandatory escalation triggers include claims where the total value exceeds $500, situations where the customer explicitly mentions seeking legal action or filing a regulatory complaint, confirmed or suspected account fraud or identity theft, customers who have contacted support three or more times about the same order without resolution, and cases involving media attention or significant social media escalation. Senior agents have broader resolution authority and can approve exceptions that standard agents cannot.

Section 3: Manager Review Process
Customers who are dissatisfied with the resolution provided by two different support agents may request a formal manager review of their case. Manager reviews are completed within two business days of the request being submitted. Manager decisions are considered final for claims with a total value below $200. For claims above $200, customers may escalate further to our Director of Customer Experience if they remain dissatisfied after a manager review. Manager reviews require the customer to provide a clear written summary of their complaint and desired resolution.

Section 4: Goodwill Compensation Guidelines
ShopMart's support team may offer goodwill compensation in cases of confirmed service failures, significant delays, or exceptional circumstances where the standard resolution does not fully address the customer experience impact. Compensation options available without manager approval include store credit up to $50, free expedited shipping on a future order, and up to 500 loyalty points added to the customer's account. Monetary compensation exceeding the original purchase price, store credit above $50, or loyalty points above 500 per incident require manager approval. All goodwill compensation decisions are documented and monitored to prevent abuse.

Section 5: Prohibited Agent Actions and Escalation Boundaries
ShopMart's customer support agents are strictly prohibited from making commitments or offering resolutions that fall outside defined policy boundaries. Agents may not promise refunds for items that are clearly outside our return policy without manager approval. Agents may not override Final Sale item restrictions without director-level approval, as these restrictions are a core business policy. Agents may not issue a second refund for items that have already been returned and refunded. Agents may not offer compensation amounts exceeding the limits in Section 4 without manager approval. Customers who claim an agent made promises outside policy should report this to our quality assurance team.
"""
    }
]

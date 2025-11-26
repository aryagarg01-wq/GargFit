def get_recommendations(purpose):
    """
    Returns a dictionary of recommendations based on the user's fitness purpose.
    """
    recommendations = {
        'weight-loss': {
            'workout': {
                'title': 'Fat Burn & HIIT',
                'description': 'Focus on high-intensity interval training (HIIT) and steady-state cardio to maximize calorie burn.',
                'exercises': ['Jump Rope (3x 2 mins)', 'Burpees (3x 15 reps)', 'Mountain Climbers (3x 30 secs)', 'Running (30 mins)'],
                'details': {
                    'intro': 'To lose weight effectively, you need to create a caloric deficit while maintaining muscle mass. HIIT is perfect for this as it burns calories during and after the workout.',
                    'schedule': [
                        'Day 1: HIIT Cardio (20 mins)',
                        'Day 2: Full Body Strength',
                        'Day 3: Active Rest (Walking)',
                        'Day 4: HIIT Cardio (20 mins)',
                        'Day 5: Lower Body Strength',
                        'Day 6: Long Walk / Hike',
                        'Day 7: Rest'
                    ],
                    'focus': 'Keep your heart rate up. Aim for 70-85% of your max heart rate during intervals.'
                }
            },
            'nutrition': {
                'title': 'Caloric Deficit',
                'description': 'Maintain a slight caloric deficit. Prioritize protein and fiber to keep you full longer.',
                'tips': ['Drink 500ml water before meals', 'Cut down on added sugars', 'Eat more leafy greens'],
                'details': {
                    'intro': 'Nutrition is 80% of weight loss. You cannot out-train a bad diet. Focus on nutrient density over calorie density.',
                    'macros': 'Protein: 40%, Fats: 30%, Carbs: 30%',
                    'foods_to_eat': ['Lean meats (chicken, turkey)', 'Leafy greens (spinach, kale)', 'Legumes and beans', 'Berries'],
                    'foods_to_avoid': ['Sugary drinks', 'Processed snacks', 'Deep-fried foods']
                }
            },
            'lifestyle': {
                'title': 'Active Lifestyle',
                'description': 'Increase your NEAT (Non-Exercise Activity Thermogenesis) by moving more throughout the day.',
                'tips': ['Take the stairs', 'Walk 10k steps daily', 'Sleep 7-9 hours'],
                'details': {
                    'intro': 'Small changes add up. NEAT accounts for a significant portion of your daily energy expenditure.',
                    'habits': [
                        'Park further away from the entrance',
                        'Stand while taking phone calls',
                        'Take a 10-minute walk after lunch',
                        'Limit screen time before bed'
                    ]
                }
            }
        },
        'muscle-gain': {
            'workout': {
                'title': 'Hypertrophy Training',
                'description': 'Focus on progressive overload with compound movements. Lift heavy and aim for 8-12 reps.',
                'exercises': ['Squats (4x 8-10)', 'Bench Press (4x 8-10)', 'Deadlifts (3x 5-8)', 'Pull-ups (3x failure)'],
                'details': {
                    'intro': 'Muscle growth (hypertrophy) requires mechanical tension, metabolic stress, and muscle damage. Progressive overload is key.',
                    'schedule': [
                        'Day 1: Push (Chest/Triceps/Shoulders)',
                        'Day 2: Pull (Back/Biceps)',
                        'Day 3: Legs',
                        'Day 4: Rest',
                        'Day 5: Upper Body',
                        'Day 6: Lower Body',
                        'Day 7: Rest'
                    ],
                    'focus': 'Time under tension. Control the eccentric (lowering) phase of every lift.'
                }
            },
            'nutrition': {
                'title': 'Caloric Surplus',
                'description': 'Eat more calories than you burn. Ensure high protein intake (1.6g-2.2g per kg of body weight).',
                'tips': ['Eat protein with every meal', 'Carbs are fuel for lifting', 'Creatine monohydrate can help'],
                'details': {
                    'intro': 'You need building blocks to build a house. Protein is that building block for your muscles.',
                    'macros': 'Protein: 30%, Fats: 25%, Carbs: 45%',
                    'foods_to_eat': ['Red meat & poultry', 'Eggs', 'Rice and potatoes', 'Nuts and seeds', 'Greek yogurt'],
                    'foods_to_avoid': ['Empty calories (alcohol)', 'Excessive junk food']
                }
            },
            'lifestyle': {
                'title': 'Recovery Focus',
                'description': 'Muscles grow while you rest, not while you train. Prioritize sleep and recovery.',
                'tips': ['Sleep 8+ hours', 'Stretch after workouts', 'Manage stress levels'],
                'details': {
                    'intro': 'Training is the stimulus; recovery is the adaptation. Without adequate sleep, your gains will suffer.',
                    'habits': [
                        'Aim for 8-9 hours of sleep',
                        'Take naps if possible',
                        'Massage or foam roll tight muscles',
                        'Stay hydrated'
                    ]
                }
            }
        },
        'general-fitness': {
            'workout': {
                'title': 'Balanced Mix',
                'description': 'A healthy mix of cardiovascular and strength training to maintain overall health.',
                'exercises': ['Jogging (20 mins)', 'Bodyweight Circuit', 'Yoga (20 mins)', 'Swimming'],
                'details': {
                    'intro': 'General fitness is about longevity and feeling good. A mix of cardio and strength ensures a healthy heart and strong bones.',
                    'schedule': [
                        'Day 1: Full Body Strength',
                        'Day 2: Cardio (Run/Swim)',
                        'Day 3: Yoga/Mobility',
                        'Day 4: Full Body Strength',
                        'Day 5: Fun Activity (Sport/Hike)',
                        'Day 6: Active Rest',
                        'Day 7: Rest'
                    ],
                    'focus': 'Consistency over intensity. Enjoy the process.'
                }
            },
            'nutrition': {
                'title': 'Balanced Diet',
                'description': 'Focus on whole foods, fruits, vegetables, lean proteins, and healthy fats.',
                'tips': ['Practice portion control', 'Limit processed foods', 'Stay hydrated'],
                'details': {
                    'intro': 'Eat real food. Not too much. Mostly plants.',
                    'macros': 'Balanced split (33/33/33)',
                    'foods_to_eat': ['Colorful vegetables', 'Whole grains', 'Fish', 'Olive oil'],
                    'foods_to_avoid': ['Highly processed foods', 'Excessive sugar']
                }
            },
            'lifestyle': {
                'title': 'Consistency',
                'description': 'The best routine is one you can stick to. Find activities you enjoy.',
                'tips': ['Find a workout buddy', 'Track your progress', 'Listen to your body'],
                'details': {
                    'intro': 'Fitness is a marathon, not a sprint. Build habits that last a lifetime.',
                    'habits': [
                        'Schedule your workouts like meetings',
                        'Find a community',
                        'Celebrate small wins'
                    ]
                }
            }
        },
        'endurance': {
            'workout': {
                'title': 'Endurance Training',
                'description': 'Long-duration, lower-intensity activities to build cardiovascular stamina.',
                'exercises': ['Long Run (45+ mins)', 'Cycling', 'Swimming Laps', 'Rowing'],
                'details': {
                    'intro': 'Endurance is about efficiency. Train your body to utilize oxygen better and burn fat for fuel.',
                    'schedule': [
                        'Day 1: Short Run (Tempo)',
                        'Day 2: Cross Training (Swim/Cycle)',
                        'Day 3: Interval Training',
                        'Day 4: Rest',
                        'Day 5: Long Slow Distance',
                        'Day 6: Recovery Run',
                        'Day 7: Rest'
                    ],
                    'focus': 'Zone 2 training. You should be able to hold a conversation while training.'
                }
            },
            'nutrition': {
                'title': 'Carb Loading',
                'description': 'Carbohydrates are your main fuel source. Ensure you have enough glycogen stores.',
                'tips': ['Eat complex carbs', 'Hydrate with electrolytes', 'Post-workout recovery meal'],
                'details': {
                    'intro': 'Glycogen is the primary fuel for endurance. Timing your carb intake is crucial.',
                    'macros': 'Protein: 20%, Fats: 20%, Carbs: 60%',
                    'foods_to_eat': ['Oats', 'Pasta', 'Bananas', 'Sweet potatoes'],
                    'foods_to_avoid': ['Heavy, fatty meals before training']
                }
            },
            'lifestyle': {
                'title': 'Pacing',
                'description': 'Learn to pace yourself. It is a marathon, not a sprint.',
                'tips': ['Gradually increase distance', 'Proper footwear is key', 'Rest days are crucial'],
                'details': {
                    'intro': 'Listen to your body to avoid overuse injuries. Increase volume by no more than 10% per week.',
                    'habits': [
                        'Invest in good shoes',
                        'Monitor resting heart rate',
                        'Prioritize foot care'
                    ]
                }
            }
        },
        'flexibility': {
            'workout': {
                'title': 'Mobility & Flow',
                'description': 'Focus on lengthening muscles and improving joint range of motion.',
                'exercises': ['Yoga Flow', 'Static Stretching', 'Pilates', 'Foam Rolling'],
                'details': {
                    'intro': 'Flexibility prevents injury and improves quality of life. Mobility is strength through range of motion.',
                    'schedule': [
                        'Day 1: Vinyasa Yoga',
                        'Day 2: Pilates',
                        'Day 3: Deep Stretching',
                        'Day 4: Yin Yoga',
                        'Day 5: Mobility Drills',
                        'Day 6: Active Flow',
                        'Day 7: Rest'
                    ],
                    'focus': 'Breathe into the stretch. Never force a position.'
                }
            },
            'nutrition': {
                'title': 'Anti-Inflammatory',
                'description': 'Foods that reduce inflammation can help with joint health and recovery.',
                'tips': ['Omega-3 fatty acids', 'Turmeric and ginger', 'Berries and antioxidants'],
                'details': {
                    'intro': 'Inflammation causes stiffness. An anti-inflammatory diet helps your joints move freely.',
                    'macros': 'Balanced, high in micronutrients',
                    'foods_to_eat': ['Salmon', 'Walnuts', 'Turmeric', 'Dark chocolate', 'Green tea'],
                    'foods_to_avoid': ['Processed meats', 'Refined carbs']
                }
            },
            'lifestyle': {
                'title': 'Mind-Body Connection',
                'description': 'Focus on breathing and body awareness.',
                'tips': ['Daily stretching routine', 'Meditation', 'Correct posture'],
                'details': {
                    'intro': 'A flexible body requires a relaxed mind. Stress causes physical tension.',
                    'habits': [
                        'Practice mindfulness',
                        'Ergonomic workspace setup',
                        'Warm baths with epsom salts'
                    ]
                }
            }
        }
    }
    
    return recommendations.get(purpose, recommendations['general-fitness'])

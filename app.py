import streamlit as st

def generate_arithmetic_sequence(first_term, common_difference, num_terms):
    """
    Generate an arithmetic sequence given the first term, common difference, and number of terms.
    
    Args:
        first_term (float): The first term of the sequence
        common_difference (float): The common difference between consecutive terms
        num_terms (int): The number of terms to generate
    
    Returns:
        list: A list containing the arithmetic sequence
    """
    sequence = []
    for n in range(num_terms):
        # Formula: a_n = a_1 + (n-1) * d
        term = first_term + n * common_difference
        sequence.append(term)
    return sequence

def main():
    # Set page configuration
    st.set_page_config(
        page_title="Arithmetic Sequence Generator",
        page_icon="🔢",
        layout="centered"
    )
    
    # App title and description
    st.title("🔢 Arithmetic Sequence Generator")
    st.markdown("""
    Generate an arithmetic sequence by providing the first term, common difference, and number of terms.
    
    **Formula:** a_n = a₁ + (n-1) × d
    
    Where:
    - a₁ = first term
    - d = common difference
    - n = term position
    """)
    
    st.divider()
    
    # Create input columns for better layout
    col1, col2, col3 = st.columns(3)
    
    with col1:
        first_term = st.number_input(
            "First Term (a₁)",
            value=0.0,
            step=1.0,
            help="The first term of the arithmetic sequence"
        )
    
    with col2:
        common_difference = st.number_input(
            "Common Difference (d)",
            value=1.0,
            step=1.0,
            help="The constant difference between consecutive terms"
        )
    
    with col3:
        num_terms = st.number_input(
            "Number of Terms",
            min_value=1,
            max_value=1000,
            value=10,
            step=1,
            help="How many terms to generate (max: 1000)"
        )
    
    # Input validation and sequence generation
    if st.button("Generate Sequence", type="primary", use_container_width=True):
        try:
            # Validate inputs
            if num_terms <= 0:
                st.error("Number of terms must be a positive integer.")
                return
            
            if num_terms > 1000:
                st.error("Number of terms cannot exceed 1000 for performance reasons.")
                return
            
            # Generate the arithmetic sequence
            sequence = generate_arithmetic_sequence(first_term, common_difference, num_terms)
            
            # Display results
            st.success(f"Successfully generated {num_terms} terms!")
            
            # Show sequence information
            st.subheader("Sequence Information")
            info_col1, info_col2, info_col3 = st.columns(3)
            
            with info_col1:
                st.metric("First Term", f"{first_term}")
            
            with info_col2:
                st.metric("Common Difference", f"{common_difference}")
            
            with info_col3:
                st.metric("Last Term", f"{sequence[-1]}")
            
            # Display the sequence
            st.subheader("Generated Sequence")
            
            # Format sequence for display
            if num_terms <= 20:
                # For small sequences, display all terms in a nice format
                sequence_str = ", ".join([str(term) for term in sequence])
                st.write(f"**Sequence:** {sequence_str}")
            else:
                # For larger sequences, show first few, last few, and provide expandable view
                first_few = sequence[:5]
                last_few = sequence[-5:]
                
                first_str = ", ".join([str(term) for term in first_few])
                last_str = ", ".join([str(term) for term in last_few])
                
                st.write(f"**Sequence:** {first_str}, ..., {last_str}")
                
                # Expandable section to show all terms
                with st.expander("View All Terms"):
                    # Display in a more compact format for large sequences
                    terms_per_row = 10
                    for i in range(0, len(sequence), terms_per_row):
                        row_terms = sequence[i:i + terms_per_row]
                        row_str = ", ".join([str(term) for term in row_terms])
                        st.write(f"Terms {i+1}-{min(i+terms_per_row, len(sequence))}: {row_str}")
            
            # Show sum if reasonable number of terms
            if num_terms <= 100:
                sequence_sum = sum(sequence)
                st.metric("Sum of Sequence", f"{sequence_sum}")
            
            # Download option for larger sequences
            if num_terms > 10:
                # Create downloadable content
                sequence_text = "\n".join([f"Term {i+1}: {term}" for i, term in enumerate(sequence)])
                st.download_button(
                    label="Download Sequence as Text File",
                    data=sequence_text,
                    file_name=f"arithmetic_sequence_{first_term}_{common_difference}_{num_terms}.txt",
                    mime="text/plain"
                )
                
        except Exception as e:
            st.error(f"An error occurred while generating the sequence: {str(e)}")
    
    # Additional information section
    st.divider()
    
    with st.expander("About Arithmetic Sequences"):
        st.markdown("""
        An **arithmetic sequence** is a sequence of numbers where the difference between consecutive terms is constant.
        
        **Examples:**
        - 2, 5, 8, 11, 14, ... (first term = 2, common difference = 3)
        - 10, 7, 4, 1, -2, ... (first term = 10, common difference = -3)
        - 5, 5, 5, 5, 5, ... (first term = 5, common difference = 0)
        
        **Properties:**
        - The nth term formula: a_n = a₁ + (n-1) × d
        - Sum of n terms: S_n = n/2 × (2a₁ + (n-1) × d)
        - Can have positive, negative, or zero common differences
        """)

if __name__ == "__main__":
    main()

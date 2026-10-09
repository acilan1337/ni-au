# Pipeline

1. loop_sqs_config.sh
2. run_sqs.sh
3. CREATE FOLDERS AND INPUT FILES FOR TESTS AND CALCULATION
4. run_vasp.sh
5. extract_results.py
6. collect_json.py
7. visualize data using database.json


## To-Do list
- create INCAR.base
- create a README
- update the loops to include the variables in the tests.

# tests to be done

+ Shell weight test: sqsgenerator shell weight 1 vs 3.
- ALGO test: ALL vs Normal. 

- LASPH test: TRUE vs FALSE. 
- MAGMOM test: ferromagnetic start, antiferromagnetic start, random paramagnetic configurations.  
- functional test: {PE, PS, B3, B5}

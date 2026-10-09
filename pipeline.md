           _________________________________________________________         
          /                                                         \        
         |    _   _   _         _   _ ___       ____  _____ _____   |        
         |   / \ | | | |  ___  | \ | |_ _| ___ |  _ \|  ___|_   _|  |        
         |  / _ \| | | | |___| |  \| || | |___|| | | | |_    | |    |        
         | / ___ \ |_| | |___| | |\  || | |___|| |_| |  _|   | |    |        
         |/_/   \_\___/        |_| \_|___|     |____/|_|     |_|    |        
         |                                                          |        
         |            [Au]===================[Ni]                   |        
         |            /||                    /||                    |        
         |           / ||                   / ||                    |        
         |        [Ni]===================[Au] ||                    |        
         |         ||  ||                 ||  ||                    |        
         |         ||  ||       (SQS)     ||  ||                    |        
         |         ||  ||                 ||  ||                    |        
         |         || [Au]================||=[Ni]                   |        
         |         || /                   || /                      |        
         |         ||/                    ||/                       |        
         |        [Au]===================[Ni]                       |        
         |                                                          |        
         |        ~ Step-by-Step Project Guideline by Elit ~        |        
          \_________________________________________________________/        
                           ^__^                                              
                           (oo)\_______                                      
                           (__)\       )\/\                                  
                               ||----w |                                     
                               ||     ||                                     
                      "Mükemmel kod, çalışan koddur."      

# Pipeline guideline

pipeline for my project has several steps: 

## 1. creating config files for creating an SQS at a particular composition.

- To create the config files (.json), I wrote a bash script. It is particularly written for Ni-Au system with 64 atoms but it can be expanded and modified. 
- It is located at `~/projects/ni-au/scripts/loop-sqs-config.sh`
- we create a folder that will be where the files are created.
- we run the bash script and it creates sqs config file at different compositions.
- it creates an empty .json file and then writes (with "cat<< EOF" command) the necessary information for the SQS configuration: FCC lattice vectors (a * [0.5 0.5 0]), atom types (Ni and Au), shell weights and the number of atoms (64).
- the created file is the input file for constructing an SQS associated with the composition. 

## 2. running the sqsgenerator based on the json file that has the configuration.

- To create SQS structures in POSCAR format, I wrote a bash script. It is particularly written to work in harmony with the previous step but it can be expanded and modified.
- It is located at `~/projects/ni-au/scripts/run-sqs.sh`
- We change directory into the folder that has all the config files created in the previous step.
- we run the script in the directory. 
- the script loops over all .json files in the directory.
- it runs the sqsgenerator for each .json file, creating a POSCAR file for each composition.
- it creates a folder with the same name as the .json file (e.g. "ni32au32")
- it moves all the files (config .json file, intermediate .mpack file, resulting POSCAR file) into the folders created.
- finally we have a folder for each composition that has all the input files for a particular calculation run.

## 3. creating and assembling a folder that has the input files for a particular calculation run.

- This step is relatively manual as it requires decisions and care. It involves deciding the type of calculation and its purpose. 
- Appropriate changes have to be made in the input files. 
- Reference input files are located in the `~/projects/ni-au/ref` folder.
- KPOINTS file is standard across all calculations. Gamma centered, 6x6x6.
- There exists several reference POTCAR's: POTCAR.au, POTCAR.ni, POTCAR.niau. 
*(under construction) there exists base INCAR files: INCAR.relax and INCAR.static. 
*(under construction) these files are optimized for au ni system.
- Those input files are first modified and then copied into the folder being created.
- This step is manually handled. 

## 4. sending the run to the SLURM, using run_vasp.sh

- Because VASP calculations are heavy, they are strictly run on HPC clusters. 
- for this project c25 and c23 clusters of CLAIX are being used.
- `~/projects/scripts/run_vasp.sh` is the script file created for running the bash script. 
- this bash script is sent to SLURM using the `sbatch` command.
- partition can be specified. I use mostly c25ms because of low waiting times. 
- time, account and mail settings can also be specified. 
- remember to write an appropriate name for the run. 

## 5. extracting the valuable information and creating a json file for results.

- after VASP runs are completed, `~/projects/ni-au/scripts/extract_results.py` is used to extract the valuable information and create a json file for results.
- this script has to be run on the calculation directory on terminal.
- the script accesses INCAR, OUTCAR, OSZICAR and POTCAR files and grabs the important information.
- the output is a .json file. the .json file is then used to populate the database.

## 6. collecting all the results into one big database.

- to collect all the information related to each run, I wrote a script `~/projects/ni-au/scripts/collect_json.py` 
- script goes over all subfolders from its parent folder (where it is run) and copies the .json files into the database.
- the database resides at `~/projects/ni-au/data/database.json`
- `~/projects/ni-au/data` folder can also include meaningful plots and tables. 

## 7. visualizing the meaningful relations from the database.

- the database can be used to access data, and arrange them into meaningful formats.
- `~/projects/ni-au/scripts/` folder can be used to find scripts for visualizing the data. 
- python, matplotlib can be used to quickly generate the plot or table required.
